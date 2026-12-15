# Proposal

## Why

`freehand web` reads every file in `src/freehand/web/` into memory once at import
(`server.py` STATIC), so editing a JS/CSS/HTML/SVG file requires restarting the
server to see the change. That is the right production default (a running server
never pairs a new page with an old API), but it makes iterating on the web UI slow:
every tweak needs a restart and a fresh token URL. A development-only mode that
reads static files from disk per request, with optional auto-reload, removes that
friction without changing production behaviour.

## What Changes

- New environment variable `FREEHAND_WEB_DEV`: when truthy (`1`/`true`/…), static
  files under `src/freehand/web/` are re-read from disk on each request, including
  files added after startup. When unset/false, responses are byte-for-byte the
  current import-time snapshot behaviour.
- Optional auto-refresh in dev mode only: the served `/` page gets a small external
  polling script (`/api/dev/reload.js`, host-gated like the other static files since
  a script tag cannot carry the token), and `GET /api/dev/reload` (behind the
  existing token/Host/Origin checks) returns a version stamp that changes when any
  web file changes. The page reloads itself when the stamp changes. Outside dev
  mode no script is injected and the routes answer like any unknown route (403
  unauthenticated, 404 once authenticated).
- `/` keeps `server.themed()` treatment in both modes.
- Host/Origin/token validation is unchanged in both modes; dev mode only serves
  files inside the WEB directory whose suffix is in the existing TYPES table.
- `daemon.build_id()` and busy-server replacement semantics are untouched.
- Docs: `docs/web-ui.md` gains a section explaining the mode, its scope (static
  frontend only; Python backend changes still need a restart), and its relation to
  `desktop/development.js`.

Non-goals: no CLI flag (env var only, CLI signature unchanged), no new dependency,
no change to `src/freehand/runtime/`, no model-visible text change, no
`desktop/development.js` removal.

## Capabilities

### New Capabilities
- `web-dev-reload`: development-mode static serving and auto-refresh behaviour for
  `freehand web`.

### Modified Capabilities
<!-- none: openspec/specs/ is empty in this repo -->

## Impact

- `src/freehand/server.py`: dev-mode read path, `/api/dev/reload` endpoint, external
  reload script injection on `/`. Everything else identical.
- `tests/test_web_dev_reload.py`: new offline tests.
- `docs/web-ui.md`: new section.
- No change to `cli.py` output, `daemon.py`, `runtime/`, or the web assets on disk.
