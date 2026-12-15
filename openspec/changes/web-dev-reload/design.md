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
- `daemon.build_id()` hashes package files; a busy background server is not replaced.
  Dev mode must not make a running server falsely advertise a new build.

## Goals / Non-Goals

Goals: per-request disk reads for static web files in dev mode only; optional
auto-refresh in dev mode only; zero observable change when the env var is off;
no auth/path weakening anywhere.

Non-goals: serving Python changes without restart, a `--dev` CLI flag, file
watchers, WebSocket/SSE additions, touching `desktop/development.js`.

## Decisions

1. **Env parsing mirrors `FREEHAND_WEB_IDLE_S` style but boolean.**
   `daemon.py` does `float(os.environ.get("FREEHAND_WEB_IDLE_S") or 600)`. For a
   boolean we accept `1`/`true`/`yes`/`on` (case-insensitive) as truthy and
   everything else (unset, empty, `0`, `false`) as off. Read once at import,
   like `STATIC` itself, so toggling the variable mid-run cannot half-flip a live
   server. Alternative: read per request — rejected, it would let one page load
   mix snapshot and disk reads.

2. **Dev read path lives next to the snapshot path in `do_GET`.**
   In dev mode, a GET whose path maps to a file name inside `WEB` with a suffix in
   `TYPES` is read from disk; `/` maps to `index.html`. Resolution uses
   `Path.name` semantics (single path segment only, no separators), then a
   `resolve()` + `is_relative_to(WEB)` check, so `../`, encoded separators and
   symlinks escaping WEB are refused. Missing file → 404, unreadable/directory →
   500 with a plain body; the handler never propagates a traceback to the page and
   the server keeps serving. Non-dev path is untouched code.

3. **Auto-refresh by polling, not SSE.**
   The session event streams are per-session SSE with tickets; adding a second
   long-lived stream type only for dev reload would entangle ticket scoping and
   `Hub` bookkeeping. Instead: `GET /api/dev/reload` returns
   `{"version": <stamp>}` where the stamp is derived from WEB files'
   `(name, size, mtime_ns)` — computed per request, no watcher thread. The stamp
   at import is the baseline; any change (edit, add, delete) flips it. The served
   `/` page in dev mode gets one inline `<script>` before `</body>` that polls
   every 1s with the page's existing `freehandAuthHeaders()`, and calls
   `location.reload()` when the version differs from the first response. No new
   token exposure: the script uses only the already-exposed header helper, and
   the endpoint sits behind the normal `allowed()` gate (plus `own_host`, which
   `do_GET` checks before routing). Outside dev mode the endpoint does not exist
   (falls through to the existing 404) and no script is injected.

4. **CSP.** The static reply sends a strict CSP (`default-src 'self'` with no
   `unsafe-inline` for scripts). An inline script would be blocked. Rather than
   weakening CSP for every page, the injected script is served as a separate
   dev-only static file? No — simplest reliable option: keep CSP unchanged and
   have the injected snippet be blocked?? No. Decision: in dev mode only, the `/`
   reply's CSP gains `'unsafe-inline'` for `script-src` … CSP has no `script-src`
   directive currently, so `default-src 'self'` covers scripts. Add
   `script-src 'self' 'unsafe-inline'` only when dev mode is on and the path is
   `/`. Production CSP bytes are unchanged. (Dev-only weakening, documented.)

   Alternative considered: inject `src="/api/dev/reload.js"` — a dev-only endpoint
   serving the poller as an external script, needing no CSP change at all. This is
   cleaner: `default-src 'self'` already allows it, and the file never exists in
   production. Chosen instead of inline+CSP. The external script still needs the
   token header, which `fetch` with `freehandAuthHeaders()` provides. It is
   injected as `<script src="/api/dev/reload.js"></script>` before `</body>` in
   dev mode only; the endpoint is behind `allowed()` like every `/api/*` route.

5. **`build_id()` untouched.** Dev mode does not alter `Hub.build`; the desktop
   replacement logic sees the same build before/after edits, preserving the
   busy-server-kept semantics. Documented in web-ui.md.

## Risks / Trade-offs

- [Dev mode serves half-written files while an editor saves] → acceptable in dev;
  reads are per-request, next refresh gets the complete file. A torn read returns
  the bytes read, never a crash (errors map to 404/500).
- [Page reloads mid-turn in dev] → auto-reload reloads the page, not the server;
  running turns continue server-side and state is re-fetched on load. Dev-only.
- [Poll every 1s per open page] → loopback only, tiny JSON; fine for dev.
- [`/api/dev/reload.js` and `/api/dev/reload` are new routes that must not weaken
  auth] → both are added inside `get()`, i.e. after `allowed()` passes. Verified
  by tests (no token → 403).
- [mtime granularity misses a same-tick edit] → stamp includes size too; a
  same-size same-tick edit is missed by polling but still picked up by the next
  manual refresh (per-request disk read). Acceptable.

## Migration Plan

None needed: feature is off unless `FREEHAND_WEB_DEV` is set. Rollback = unset
the variable (or revert the commit). OpenSpec archive after merge, per coordinator.

## Open Questions

None blocking. Poll interval (1s) is a detail, tunable in code.
