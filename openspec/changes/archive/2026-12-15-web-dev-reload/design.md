# Design

## Context

See proposal.md. Current state (`src/freehand/server.py`):

- `STATIC` snapshot read at import (lines 45-51); `do_GET` serves from it and only
  then falls through to the authenticated API (`allowed()`), which checks Host,
  Origin and the bearer token.
- `/` is passed through `themed()`; every reply already carries
  `Cache-Control: no-store`, so a plain refresh always re-fetches.
- The page keeps its token in `localStorage`/`sessionStorage` (`auth.js`) and sends
  it as an `Authorization` header via `window.freehandAuthHeaders()`; relative URLs
  loaded by the browser itself use path-scoped tickets instead.
- `desktop/development.js` already does read-from-disk override for the Electron
  shell by intercepting the protocol. The browser path (`freehand web`) has no such
  layer.
- `daemon.build_id()` hashes the real package tree; a busy background server is not
  replaced. Dev mode must not make a running server falsely advertise a new build.

## Goals / Non-Goals

Goals: per-request disk reads for static web files in dev mode only; optional
auto-refresh in dev mode only; zero observable change when the env var is off;
no auth/path weakening anywhere.

Non-goals: serving Python changes without restart, a `--dev` CLI flag, file
watchers, WebSocket/SSE additions, touching `desktop/development.js`.

## Decisions

1. **Env parsing mirrors `FREEHAND_WEB_IDLE_S` style but boolean.**
   `daemon.py` does `float(os.environ.get("FREEHAND_WEB_IDLE_S") or 600)`. For a
   boolean we accept `1`/`true`/`yes`/`on` (case-insensitive, stripped) as truthy
   and everything else (unset, empty, `0`, `false`, `2`) as off. Read once at
   import, like `STATIC` itself, so toggling the variable mid-run cannot flip a
   live server. Alternative: read per request — rejected, it would let one page
   load mix snapshot and disk reads.

2. **Dev read path lives next to the snapshot path in `do_GET`.**
   In dev mode, a single-segment GET path whose (unquoted) name has a suffix in
   `TYPES` is read from disk; `/` maps to `index.html` and is still themed.
   `/index.html` is excluded from the single-segment branch so it falls through
   exactly like production (no STATIC key; 403 unauthenticated, 404 otherwise).
   Containment is implemented as: name has no `/`, `\` or NUL and is not `.`/`..`;
   the path is resolved and its parent must be the resolved WEB directory itself
   (so symlinks escaping WEB are refused); the target must be a regular file.
   Missing file, directory, or OS-rejected names → not served (the request falls
   through to `allowed()`/`get()` for production-parity 403/404). Other read
   failures (permission, I/O) raise out of `dev_static()` and are answered 500
   with the existing `unexpected()` shape, logged to stderr (dev only). The
   handler never propagates a traceback to the page. Unknown single-segment
   paths likewise fall through: no pre-auth 404, so no existence oracle.

3. **Auto-refresh by polling, not SSE, delivered as an external script.**
   The session event streams are per-session SSE with tickets; adding a second
   long-lived stream type only for dev reload would entangle ticket scoping and
   `Hub` bookkeeping. Instead: `GET /api/dev/reload` returns
   `{"version": <stamp>, "dev": true}` where the stamp is a hash of the WEB
   page files' `(name, size, mtime_ns)` (TYPES suffixes only, names hashed as
   bytes, a file vanishing mid-scan stamps as `name:gone`) — computed per
   request, no watcher thread. There is no import-time baseline: the poller's
   first response is its baseline, and any later difference reloads the page.
   The served `/` page in dev mode gets `<script src="/api/dev/reload.js">`
   before `</body>` (before `</html>` if an edited page has no `</body>`). The
   poller script itself is a constant with no secret, so `do_GET` serves it in
   the pre-auth branch next to `/api/model-icons/` — a `<script src>` request
   cannot carry Authorization, and requiring a token there made auto-reload
   dead in browsers; the Host check above is its whole exposure, like the other
   static files. The poll it makes (`fetch` with `freehandAuthHeaders()`) goes
   to `/api/dev/reload`, which stays behind `allowed()`. No new token exposure.
   Outside dev mode no script is injected; the reload routes fall through to
   the existing 403/404. The strict static CSP is unchanged in both modes:
   `default-src 'self'` already allows the external script. The poller polls
   every 1s with an AbortController timeout, one poll in flight at a time, and
   logs each distinct failure once.

4. **`build_id()` untouched.** Dev mode does not alter `Hub.build`; a running
   server keeps reporting the build it started with, preserving the
   busy-server-kept semantics. `build_id()` itself still hashes the real
   package tree, so the next background start sees web edits as a new build, as
   today. Documented in web-ui.md.

## Risks / Trade-offs

- [Dev mode serves half-written files while an editor saves] → acceptable in dev;
  reads are per-request, next refresh gets the complete file. A torn read returns
  the bytes read, never a crash (errors map to 404/500).
- [Page reloads mid-turn in dev] → auto-reload reloads the page, not the server;
  running turns continue server-side and state is re-fetched on load. Dev-only.
- [Poll every 1s per open page] → loopback only, tiny JSON; fine for dev.
- [The poller script is host-only, not token-gated] → it is a constant with no
  secret and no data; the poll endpoint it calls still requires the token.
  Accepted, same exposure as the other public static assets.
- [A same-size edit landing within the same mtime_ns tick] → polling may miss
  it until the next change; a manual refresh always reads current disk bytes.
  Acceptable.

## Migration Plan

None needed: feature is off unless `FREEHAND_WEB_DEV` is set. Rollback = unset
the variable (or revert the commit). OpenSpec archive after merge, per coordinator.

## Open Questions

None blocking. Poll interval (1s) is a detail, tunable in code.
