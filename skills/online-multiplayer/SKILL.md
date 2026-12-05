---
name: online-multiplayer
description: Plans and builds online multiplayer for a turn-based game or other shared-state app with an authoritative server - a pure rules engine shared by client and server, a versioned schema-validated wire protocol, per-player redacted views, seq-numbered event batches with idempotent intents, reconnect with replay or snapshot, an event log with snapshots that survives restarts, rooms and lobbies, presence, bots that take over dropped seats, sign-in with rotating refresh tokens, and end-to-end tests. Use when the user asks to add online play, multiplayer, netcode, rooms or lobbies, a game server, reconnect or resync, hidden information, turn timers, or to take a local or hot-seat game online. Works best with TypeScript (Node server, WebSockets, Zod), but the design carries to any stack.
---

# Online multiplayer

The server is the referee. Clients send **intents**; the server checks each with the same rules
engine the client uses, applies it, logs it, and sends every seat its own redacted result. Solo
and online play share one client interface, so the UI never knows which it drives.

Read [architecture.md](architecture.md) for message shapes, reconnect rules and the persistence
model before writing code. Use [checklist.md](checklist.md) to review an existing setup or before
calling the work done.

## Steps

1. **Look first.** Find the game's state, actions and rules. Ask the user only what the code
   cannot answer: hidden information? simultaneous moves (discards, trade replies)? bots? turn
   timers? accounts or guests? where it will be hosted?
2. **Make the engine pure** (its own package): `applyAction(state, action) -> { state, events }`
   or a typed error, `legalActions`, `viewFor(state, seat)` and `eventsFor(events, seat)` for
   redaction, a seeded RNG kept in state, and `autoAction` for timeouts. No I/O, no clocks, no
   `Math.random`. Everything else depends on this; get it right and tested before networking.
3. **Write the protocol package**: schemas (Zod) for actions, events, views, socket messages and
   REST bodies, with a compile-time check that they match the engine types. Add
   `PROTOCOL_VERSION` and `MIN_PROTOCOL_VERSION` with a history comment, and a lenient parser
   that skips unknown events and fields. Document every message and error code in its README.
4. **Build the server**: REST for sessions and rooms, three sockets (game, room, lobby). One
   runtime per game with a promise-chain **action queue**: everything that changes state goes
   through it. Write each batch to the event log *before* sending it. Snapshot every N events and
   rebuild running games on boot.
5. **Build the client connection**: a `GameConnection` interface with a local implementation
   (engine plus bots in a Web Worker) and a remote one (WebSocket, `lastSeq`, `clientSeq`,
   backoff, resync on a gap). The game store implements one `ConnectionSink`.
6. **Add the social layer** only as needed: rooms with codes, ready flags and host controls,
   presence on a lobby socket, friends by code, invites, kick, host migration, bot takeover after
   a grace period.
7. **Test it**: engine property and fuzz tests, server tests against an in-memory database with
   fake bots and a fake identity provider, and an end-to-end script that runs a whole game
   through the real client connection with bots as the players, killing sockets and restarting
   the server midway.
8. **Ship it**: one container, health check, secrets only in env, a reverse proxy or tunnel in
   front (`TRUST_PROXY_HOPS`), migrations on boot, and a version gate so old clients see an
   update notice instead of breaking.

## Rules that save you later

- Never trust the client. Every intent goes through the engine on the server; the client runs
  the engine only to show legal moves and to apply events.
- Redact on the server, per seat. A spectator gets `viewFor(state, null)`. Hidden seeds and deck
  order never leave the server; draw the public board seed apart from the game seed.
- `seq` is per game and shared by all seats; `clientSeq` is per seat. Repeated `clientSeq` is
  re-acked, never applied twice.
- Long work (bot search) runs outside the action queue, with an `AbortSignal` and a time limit,
  and its move is re-checked for legality when it returns.
- Bump the protocol version for any change an installed client would misread. Additive optional
  fields need no bump.
- Keep the plan in a doc in the project (for example `docs/online.md`) and update it as you go.
