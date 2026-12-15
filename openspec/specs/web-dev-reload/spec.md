# web-dev-reload Specification

## Purpose

Development mode for `freehand web`: when `FREEHAND_WEB_DEV` is enabled, static
web files are read from disk per request and the page can auto-refresh on change;
when it is not enabled, serving is exactly the import-time snapshot of today.

## Requirements

### Requirement: Dev mode is opt-in via FREEHAND_WEB_DEV

Static files SHALL be read from disk per request only when the `FREEHAND_WEB_DEV`
environment variable is truthy (`1`, `true`, `yes`, `on`, case-insensitive). In
every other case (unset, empty, `0`, `false`) serving SHALL use the import-time
snapshot exactly as before.

#### Scenario: Enabled with 1
- **WHEN** the server starts with `FREEHAND_WEB_DEV=1` and a web file is edited on disk
- **THEN** the next GET of that file returns the new content without a restart

#### Scenario: Disabled by default
- **WHEN** the server starts without `FREEHAND_WEB_DEV` and a web file is edited on disk
- **THEN** the next GET still returns the content captured at startup

### Requirement: Dev mode serves existing and new files

In dev mode, a GET for a file inside the web directory whose suffix is in the
existing static type table SHALL return the current on-disk bytes with the same
Content-Type as production, including files created after startup. Unknown
suffixes SHALL NOT be served.

#### Scenario: Edited file
- **WHEN** dev mode is on and `app.js` is modified on disk
- **THEN** GET `/app.js` returns the modified bytes as `text/javascript`

#### Scenario: New file
- **WHEN** dev mode is on and a new `extra.css` is created in the web directory
- **THEN** GET `/extra.css` returns its bytes without a restart

#### Scenario: Unknown type not served
- **WHEN** dev mode is on and `notes.txt` exists in the web directory
- **THEN** GET `/notes.txt` is not served as a static file

### Requirement: Production behaviour unchanged when dev mode is off

With `FREEHAND_WEB_DEV` unset or false, every response SHALL be byte-for-byte
identical to current behaviour: snapshot content, content types, headers, and
routing.

#### Scenario: Snapshot still served
- **WHEN** dev mode is off and a web file changes on disk after startup
- **THEN** GET returns the startup bytes and a file created after startup returns 404

### Requirement: Root page keeps theme treatment in dev mode

In dev mode, GET `/` SHALL still pass through `themed()` so the configured
`web_theme` is applied to the freshly read `index.html`.

#### Scenario: Themed dev root
- **WHEN** dev mode is on, `web_theme` is `light`, and `index.html` is edited on disk
- **THEN** GET `/` returns the edited page with `data-theme="light"` applied

### Requirement: Path and host safety are not weakened

Dev mode SHALL only serve files inside the web directory, SHALL refuse paths
that escape it (including `..` and encoded separators), and SHALL keep the
existing Host/Origin/token checks for both static and API routes unchanged.

#### Scenario: Traversal refused
- **WHEN** dev mode is on and GET `/../server.py` (or an encoded equivalent) is requested
- **THEN** the file outside the web directory is not returned

#### Scenario: Foreign host refused in dev mode
- **WHEN** dev mode is on and a request arrives with a Host header that is not this server's own
- **THEN** the response is 403 before any file content is served

### Requirement: Dev read failures do not break the server

If a dev-mode file vanished, is a directory, or cannot be read, the server SHALL
return 404 or 500 with a plain body (no traceback) and SHALL keep serving other
requests.

#### Scenario: Deleted file
- **WHEN** dev mode is on and a previously served web file is deleted
- **THEN** its GET returns 404 and a subsequent GET of `/` still succeeds

### Requirement: Auto-refresh exists only in dev mode

In dev mode, the served `/` page SHALL include the reload poller script and
`GET /api/dev/reload` SHALL return a version stamp that changes when any web
page file changes and SHALL be behind the existing authentication. Outside dev
mode, no script SHALL be injected and the routes SHALL answer like any unknown
route (403 unauthenticated, 404 once authenticated).

#### Scenario: Stamp changes after edit
- **WHEN** dev mode is on and a web file is edited
- **THEN** `GET /api/dev/reload` with a valid token returns a different version than before the edit

#### Scenario: Polling requires auth, script load does not
- **WHEN** dev mode is on and `GET /api/dev/reload` is requested without a valid token
- **THEN** the response is 403, while `GET /api/dev/reload.js` without a token returns the poller script

#### Scenario: No auto-refresh in production mode
- **WHEN** dev mode is off
- **THEN** GET `/` contains no reload poller, `GET /api/dev/reload` returns 404 with a token
  (403 without), and `GET /api/dev/reload.js` likewise returns 404 (403 without)

### Requirement: A running server's reported build is unaffected

Dev mode SHALL NOT change what a running server reports, so a busy background
server is never falsely presented as a new build. `build_id()` still hashes the
real package tree, so the next background start sees web edits as a new build and
Python backend changes still require a restart.

#### Scenario: Running build unchanged by web edits
- **WHEN** dev mode is on and a web file is edited
- **THEN** `GET /api/ping` on the running server reports the same build as before the edit
