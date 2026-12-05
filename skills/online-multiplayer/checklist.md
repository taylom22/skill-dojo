# Online multiplayer checklist

Use this to review an existing setup or before calling the work done.

## Engine
- [ ] Pure: no I/O, no clock, no `Math.random`; RNG state lives in game state
- [ ] `viewFor(state, seat)` and `eventsFor(events, seat)` hide other hands, deck order and seeds
- [ ] `autoAction` exists for every phase that can wait on a player
- [ ] Replay from `(config, seed, actions)` gives the same state as live play (tested)

## Protocol
- [ ] Every message and REST body has a schema; both sides validate
- [ ] Schemas are checked against engine types at compile time
- [ ] `PROTOCOL_VERSION` / `MIN_PROTOCOL_VERSION` with a history comment
- [ ] Client parses leniently (skips unknown events and fields) and resyncs if it skipped any
- [ ] README lists every message, route and error code

## Server
- [ ] Every intent is checked by the engine on the server
- [ ] One action queue per game; bots search outside it with abort and a time limit
- [ ] Batch written to the log before anyone is told
- [ ] Snapshots every N events; running games rebuilt on boot (tested)
- [ ] `clientSeq` idempotent; illegal intents change nothing
- [ ] Dropped seats held; empty game pauses; bot takeover after the grace period; reclaim works
- [ ] Turn timer plays `autoAction`
- [ ] Sessions checked per request; logout closes that user's sockets
- [ ] Rate limits, socket caps, text sanitizing, CORS and proxy hops set

## Client
- [ ] One `GameConnection` interface for local and remote play
- [ ] Applies batches in `seq` order; resyncs on a gap
- [ ] Refreshes the token before each connect; backoff on reconnect
- [ ] Stops retrying on version errors and shows an update notice
- [ ] Shows connection status, who is away, paused, and taken-over seats

## Ops
- [ ] One container with a health check; secrets only in env, never in the repo
- [ ] Migrations run on boot; database backed up
- [ ] Client release ships before a server that raises the minimum protocol
- [ ] End-to-end test plays a full game with dropped sockets and a server restart
