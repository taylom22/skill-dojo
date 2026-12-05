# Architecture reference

A proven layout for an authoritative-server, turn-based online game. Names are suggestions.

## Packages

```
packages/engine     pure rules: state, actions, events, viewFor, eventsFor, RNG, replay
packages/protocol   Zod schemas for everything on the wire, PROTOCOL_VERSION, error codes
packages/ai         bots (optional): decide(ctx) sync, chooseAsync(ctx, {signal}) for long searches
apps/server         REST + WebSockets (for example Fastify + ws), store (Drizzle: Postgres or PGlite)
apps/client         UI; connection/ holds local.ts, remote.ts, lobby.ts, types.ts
e2e/                scripts that play whole games through the real client connection
```

The engine package must not import anything with I/O. The protocol package imports engine types
only. Server and client both depend on engine and protocol.

## Engine contract

- `applyAction(state, action, seat)` returns `{ state, events }` or a typed error with a reason.
  `tryApplyAction` for a non-throwing check.
- `legalActions(state, seat)`, `awaitingSeats(state)` (more than one seat may owe an answer),
  `autoAction(state, seat)` for timer expiry and takeover, `isGameOver`, `winnerOf`.
- `viewFor(state, seat | null)`: public state plus that seat's private section. Counts, not
  contents, for other hands and decks. Shuffled decks are shown sorted, never in order.
- `eventsFor(events, seat)`: the same events with private details removed for other seats
  (stolen card type, drawn card).
- The RNG state lives in `GameState`, seeded from a server secret, so replay from
  `(config, seed, actions)` is exact. That gives you replays, history and restart recovery for
  free.

## Protocol

Every message is a JSON text frame with a `type`, validated with a discriminated union on both
ends. Errors: `{ type: 'error', code, message, clientSeq? }` with stable codes (`badMessage`,
`unsupportedVersion`, `unauthorized`, `notFound`, `notYourSeat`, `illegalAction`, `staleIntent`,
`rateLimited`, `gamePaused`, `internal`). REST errors: `{ error: { code, message } }`.

Client to server (game socket):

| Message  | Fields                                      | Notes                                   |
| -------- | ------------------------------------------- | --------------------------------------- |
| `hello`  | `protocol, accessToken, gameId, lastSeq`    | must be first; `lastSeq` null at first  |
| `intent` | `clientSeq, payload: Action`                | `clientSeq` from `welcome.nextClientSeq`|
| `chat`   | `text, emote?`                              | outside the seq stream                  |
| `resync` |                                             | asks for a snapshot                     |
| `ping`   | `t`                                         | answered with `pong`                    |

Server to client:

| Message    | Fields                                                     |
| ---------- | ---------------------------------------------------------- |
| `welcome`  | `seat \| null, seq, mode: fresh\|replay\|snapshot, nextClientSeq, reclaimed?` |
| `snapshot` | `seq, view` (replaces client state)                        |
| `events`   | `batches: { seq, actor, action, clientSeq, events, view? }[]` |
| `ack`      | `clientSeq, seq`                                           |
| `prompt`   | `awaiting, yourMove, deadline`                             |
| `presence` | `seats: { seat, connected, controlledByBot, takenOver }[], paused` |
| `chat`, `error`, `pong` |                                               |

One applied action is one **batch**. `action` and `clientSeq` are sent only to the acting seat;
other seats rebuild from events. Attach `view` to a batch only when events cannot carry a private
reveal.

**Versioning.** `isCompatible(v)` = `MIN <= v <= CURRENT`. Out of range: send
`unsupportedVersion` with `whoMustUpdate` and close 1008; the client stops retrying and shows an
update notice. `GET /config` exposes both numbers. Ship the client before (or with) a server that
raises `MIN`.

## Connect, play, reconnect

1. Client refreshes its access token, opens the socket, sends `hello`.
2. Server checks the token and version, finds the seat, sends `welcome`, then catches the client
   up: `replay` (one `events` message with every batch after `lastSeq`) when it still has them;
   `snapshot` when `lastSeq` is null, ahead, or too old. Then `presence` and `prompt`.
3. Intent: check with the engine inside the action queue. Legal: append to the log, then `ack`
   the sender and send `events` to all seats, then `prompt`. Illegal: `error illegalAction`,
   state unchanged, `clientSeq` still used up. Repeated `clientSeq`: re-ack. A jump: `staleIntent`.
4. Client applies batches strictly in `seq` order. A gap or an unparseable event means `resync`.
5. Socket drops: the seat is held. Nobody connected: the game pauses (bots and timers stop). Away
   longer than `disconnectGraceSeconds` while others play: a bot takes the seat; on return
   `welcome.reclaimed = true`.
6. Client reconnect backoff: 500, 1000, 2000, 4000, 8000, 15000 ms (the last repeats). Do not
   retry on 4401 (signed out) after a failed refresh, on 1008 version errors, or when the game
   was opened somewhere else (close the older socket with its own code).

Close codes: 1008 policy (version, no hello in 10 s), 4401 unauthorized or logged out, 4403
kicked or left a room, 4408 too many sockets (oldest closed).

## Server runtime

- One `GameRuntime` per running game, held by a `GameManager`.
- `enqueue(fn)`: `this.chain = this.chain.then(fn)`. Intents, bot moves, timers, takeovers and
  resyncs all go through it, so actions never interleave.
- Bots: wait `botThinkMs`, then `chooseAsync` outside the queue with an `AbortSignal`; when it
  returns, enqueue the move and re-check it. On reject or `botMaxThinkMs`, play `decide` or
  `autoAction`. Abort when the game pauses, stops, or the player takes the seat back.
- Turn timer: a deadline per stage; on expiry enqueue `autoAction` for each human seat that owes
  a move.
- Make bots, clock and identity provider injectable (`createServer({ botFactory, googleHttp })`)
  so tests are deterministic and offline.

## Persistence

Tables: `users`, `sessions` (hashed refresh tokens), `rooms`, `room_seats`, `games`,
`game_players` (seat, user, final points, won), `game_events` (game, seq, actor, action,
events), `game_snapshots` (game, seq, state). Optional: `friendships`, `blocks`, `allowlist`.

- Write the event row before telling anyone. Snapshot every `SNAPSHOT_EVERY` (about 50) events.
- On boot: load each active game's latest snapshot, re-apply the events after it.
- Finished games stay: history, stats and replays read `game_players` and `game_events`.
- An embedded Postgres (PGlite) for development and single-box hosting; `DATABASE_URL` for real
  Postgres. Migrations run on boot.
- Keep ephemeral things (invites, kick lists) in memory and say so in the docs.

## Rooms and lobby

- REST does the actions; the room socket only pushes a full `Room` on every change.
- Room: 6-character code, `visibility` (`private` by code or invite, `friends` also listed to
  the host's friends), seats (human or bot with difficulty), ready flags, settings that map
  one-to-one to the engine's game config, host id.
- Host: add or remove bots, change settings, kick (closes their room socket 4403), shuffle seats,
  start, take over an away seat. Host leaves: the lowest human seat becomes host; last human
  leaves: delete the room. A running game is rejoined, not left.
- Start: create the game, every member gets `room { status: 'playing', gameId }` and opens the
  game socket.
- Lobby socket (one per signed-in app): `lobbyHello`, then server push only: friend presence
  (`offline`, `online`, `inLobby`, `inGame`, computed from open sockets and pushed on change),
  friend requests, invites, `yourMove` notices. Not replayed: reload over REST after reconnect.

## Auth

- Guests (`POST /sessions/guest`) for development; OAuth (authorization code + PKCE, loopback
  redirect for desktop apps; the server holds the client secret and verifies the ID token).
- Access token about 15 minutes; refresh token about 30 days, **rotated** on every refresh and
  stored hashed. Check the session against the database on every request so logout is instant,
  and close that user's sockets on logout.
- Optional allowlist and admin emails from env.

## Hardening

- Per-address HTTP rate limits (tighter on sign-in), per-socket message limits, a cap on rooms
  and sockets per user.
- Strip control, bidi and zero-width characters from names and chat. `no-store` and `nosniff`
  on every response. `CORS_ORIGINS` also gates WebSocket origins.
- Trust exactly the number of proxies in front (`TRUST_PROXY_HOPS`).
- Collect crash reports from clients and server 5xx errors into one log, scrubbed of tokens and
  emails.

## Testing

- Engine: rules tests, property and fuzz tests (random legal play never breaks invariants),
  replay equals live play, `viewFor` leaks nothing.
- Protocol: schema round-trips, schemas assignable to engine types.
- Server: in-memory store, fake bots, fake identity provider with its own key pair; cover authz
  (another seat's intent, a non-member's room), reconnect modes, restart recovery, rate limits.
- End to end: start the server, sign in N clients, play a whole game with bots driving the real
  client `RemoteConnection`, drop sockets and restart the server midway, and check every
  client's state equals `viewFor` from the server at the end.
