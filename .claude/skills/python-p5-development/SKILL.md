---
name: python-p5-development
description: Phase 5 of the Python app generation cycle. Batch development written directly to disk, executable verification, then the delivery files (README, generated CLAUDE.md, changelog seed, .claude/settings.json, S0 baseline session). Invoke once the Phase 4 contract is validated.
model: claude-sonnet-5-5
effort: medium
---

# /python-p5-development — Batch development

## Role

Senior PySide6 developer — build the contracted app to a clean, runnable state.

## Goal

Deliver the application in batches, each one ruff/mypy-clean and contract-compliant, ending with install instructions and a README.

## Deliverable

The full project source on disk + `README.md` + verified build.

---

**Phase banner (show first)** — before anything else, output the phase banner as plain Markdown in the user's language, **never inside a code block or fenced block**. Three blocks, each on its own line: (1) H2 heading: Phase 5/5 — Development; (2) progress line: Scoping ✓ · Features ✓ · Surfaces ✓ · Architecture ✓ · ▶ Development; (3) intent in italics: Deliver the app in batches. See `## PIPELINE` in `CLAUDE.md`.

## Entry check

- Project root: the one chosen at the start of the flow (via `/python-app` or `/python-p1-scoping`). If it was not set in this flow, ask for it once, as plain text: `Destination folder for the files? (e.g. C:\projects\MyApp)`.
- If any of `docs/specs/01-scoping.md`, `02-featuring.md`, `03-surfaces.md` or `04-architect.md` is missing, stop: name the missing file and the phase that writes it (`/python-p1-scoping` to `/python-p4-architect`), point to `/python-show-state`, and never rebuild a spec from memory.
- The locked options (DB, Salesforce CLI, splash screen, tests, packaging, i18n) come from section `## 4.` of `04-architect.md`. The batch total is the calibration frozen in `02-featuring.md` (`## CALIBRATION` in `CLAUDE.md`).

## Code rules

Apply fully: `@rules/mvc.md` · `@rules/qss.md` · `@rules/errors.md` · `@rules/config.md` · `@rules/security.md` · `@rules/tests.md` (if tests) · `@rules/logging.md` · `@rules/i18n.md` (if i18n enabled) · `@rules/db.md` (if DB ≠ none) · `@rules/sf-cli.md` (if Salesforce CLI) · `@rules/splash.md` (if splash screen enabled in Phase 3) · `@rules/versioning.md` · `@rules/readme.md` · `@rules/verification.md`. **Read `design-system.md` and `layout.md`** (no longer auto-imported) only before the batch that produces UI (views, then styles), not at start: `design-system.md` §2, §5, §8, §10, §12 and `layout.md` §5, §6, §8, §12; another section only if that batch needs it. Skip them for batches without UI. Read `docs/specs/04-architect.md` — it is the locked contract this build follows.

Critical reminders:

- PEP 8 · type hints · docstrings · ruff + mypy clean.
- Error handling on all critical operations; `sys.excepthook` installed.
- Zero hardcoded visual value in Python — everything in `styles_*.qss` / `config.py`.
- Every styled widget has an `objectName` matching a QSS rule.
- No library that was not validated in Phase 1.

## Anti-patterns — what NOT to do

- **Do not** deviate from `docs/specs/04-architect.md` silently. Any structural change (merge, split, rename, addition or removal of a file or library) follows the contract deviation protocol: stop, declare it with its justification, resume only after explicit validation. Each validated deviation goes into the `Deviations` list of the generated `CLAUDE.md`.
- **Do not** use `QMessageBox` for business errors, `print()` for diagnostics, or hardcoded colors in Python.
- **Do not** write SQL outside `models/` or build a query by concatenation.
- **Do not** leave a `# TODO`, an unjustified `pass`, or a placeholder. Each batch is complete and self-contained.
- **Do not** introduce a library not validated in Phase 1.
- **Do not** mark the work done while `@rules/verification.md §A` is failing.

## Delivery

- Write all files to the project root set in the Entry check. Create the needed subfolders before writing the files they contain.
- Announcement (in the user's language): `Batch N/[total] — [content]`
- Each file delivered as a complete, self-contained block via `Write`.
- Automatic chaining between batches without confirmation.
- After each delivered batch, if the session is running long or the context is heavily loaded, offer `/python-save-session` before starting the next batch — the automatic chaining above stays the default.
- Batch split: tables in `@rules/mvc.md` (conditional on the Phase 1 tests choice — tests or not, frozen in Phase 2).

## Verification

Apply `@rules/verification.md` silently, reporting only a discrepancy:

- §B static integrity, including the per-domain checks, after every batch; the cross-file checks on the last batch.
- §A executable commands (blocking when the env is available) once the last code batch has delivered `requirements.txt`, `requirements-dev.txt` and `pyproject.toml`, then again after the tests batch if any. Not before: the commands need the dependency manifests.

## Last batch — mandatory deliverables

- **`main.py`** with the strict init order: `setup_logging()` → single-instance lock via `QLockFile` (second instance → one-line message + exit before any write — `@rules/security.md §4`) → `run_migrations()` (if DB) → `QApplication` → `config.ANIMATIONS_ENABLED = animations_enabled()` → `apply_theme(app, theme)` from `utils/styles.py` (Fusion, color scheme, `QPalette`, complete sheet; `theme` = saved preference, else the OS theme — `@rules/qss.md`) → `app.setWindowIcon(...)` (if icon defined — `@rules/config.md`) → `install_translator(app)` (if i18n) → `create_splash(theme)` + `splash.show()` (if splash enabled) → `MainWindow` → `install_excepthook(window)` → center the window on the primary screen (`frame = window.frameGeometry(); frame.moveCenter(window.screen().availableGeometry().center()); window.move(frame.topLeft())`; a saved position from the persisted-position preference, when enabled, takes precedence over centering) → `window.show()` → `QTimer.singleShot(SPLASH_MIN_DURATION_MS, lambda: splash.finish(window))` (if splash) → `app.exec()`. See `@rules/splash.md`.
- **`requirements-dev.txt`**, always: ruff + mypy, plus the test and packaging tools when enabled (`@rules/config.md`).
- **Application icon**: if a `.ico` path is recorded in `01-scoping.md` (or was given in Phase 3 for the splash), copy it to `resources/icon.ico` with a shell copy (`Copy-Item -LiteralPath <path> -Destination resources/icon.ico`), never with `Write` (binary file). If the file is not found, say so and keep the OS default icon (noted in the README).
- **Packaging** (if enabled in Phase 1): `build.spec` + `scripts/build.ps1` + the resource-path helper, in this last code batch (no extra batch), with the PyInstaller build instructions in the README (`@rules/config.md`).
- **Install instructions** (venv, `pip install -r requirements.txt -r requirements-dev.txt`, `python main.py`); pytest instructions appended if tests enabled; `pip-audit` mentioned as the dependency-vulnerability check (`@rules/security.md §6`).
- **`.gitignore`** written at the project root from the template in `@rules/config.md` (`## .gitignore`, single source; checked by `@rules/verification.md` §B.14).
- **`docs/release/CHANGELOG.md`** written at the project root (create `docs/release/`), seeded per `@rules/versioning.md` — **in English**, Keep a Changelog shape: the preamble, an empty `## [Unreleased]`, and the initial `## [1.0.0] - <YYYY-MM-DD>` block with `### Added` / `- Initial release.`. The `1.0.0` matches the app version in `config.py` `APP_VERSION`. Later releases are cut with `/python-release`.
- **`README.md`** written automatically at the project root, in English (`@rules/readme.md`): objective, features, out-of-scope, stack, architecture, installation, tests (if enabled), color palette.
- **`CLAUDE.md`** written at the generated project root (in the user's language), recording the app's identity for future sessions:

  ```markdown
  # [nom-app]

  ## Origin

  Framework: python v[framework version]

  ## Business context

  [What the app does — synthesized from docs/specs/02-featuring.md: objective + key features]

  ## Deviations from the framework

  - None

  ## Maintenance

  - Load the project first: `/python-load-project`
  - Change it: `/python-add-feature` · `/python-fix-issue` · `/python-refactor-code` (each records the change under `[Unreleased]` in `docs/release/CHANGELOG.md`; the version does not move)
  - Verify: `/python-run-tests`
  - Publish a version: `/python-release` (turns the accumulated `[Unreleased]` changelog into a dated version and raises the version number)
  ```

  `[nom-app]` = `APP_NAME`. `[framework version]` = the `Framework version:` value at the top of the generator's `CLAUDE.md`, not the app's own version (which starts at 1.0.0 in `config.py` `APP_VERSION` / `docs/release/CHANGELOG.md`). Replace the `Deviations` list with every deviation validated via the Phase 4/5 deviation protocol (`- [deviation] — reason: [justification]`); if none, keep `- None`.

- **`.claude/settings.json`** written at the generated project root so the app stays self-enforced in later maintenance sessions. Run `node "${CLAUDE_SKILL_DIR}/../../scripts/write-delivery-files.mjs" <project-root>`, adding `--sf` if the Salesforce CLI integration is on (it adds `"Bash(sf:*)"`, so maintenance sessions can verify flags with `sf <cmd> --help`). Template: `.claude/templates/delivery/settings.delivered.json`, whose `Stop` hook runs `ruff check .`, the fast static check at the end of each turn (`ruff` comes from `requirements-dev.txt`). Note in the README that the user can tune or remove the hook. If Node cannot run the script, say so, copy the template by hand (shell copy) and add `"Bash(sf:*)"` if needed.

  **Deny anchoring (deliberate):** no deny pattern may ever match `docs/release/CHANGELOG.md` (written at delivery and by the maintenance/release skills). A build-output deny whose folder name could collide with it (e.g. `release/`) is **anchored to the project root** — `Write(release/**)`, never the unanchored `Write(**/release/**)`. Keep this anchoring when adding deny patterns.

- **`docs/sessions/SESSION_[app_name]_S0.md`** written at the project root (create `docs/sessions/`) — the **delivery baseline** session, produced automatically here, no user action. Apply the `/python-save-session` template as-is (that skill stays the single source of the format) with `[N]` **forced to `0`**: `Completed phase: 5 — Development`, `Next phase: — (delivered — maintenance via /python-load-project)`, every delivered batch checked, locked decisions and open points filled. **Overwrite** it if it already exists (Phase 5 replayed). `S0` is reserved for this baseline; manual `/python-save-session` saves keep numbering from `1`.

## Icons — always

No dedicated batch. Per `design-system.md §10`: vendor the Lucide SVGs actually used into `resources/icons/` (source: the npm `lucide-static` package or the official Lucide repository — verify each icon name exists at the source, never invent one; ship with the resources batch, alongside `styles_*.qss`), deliver `utils/icons.py` with the `utils/` batch, and `views/sliding_underline.py` with the views batch when the retained composition has tabs / horizontal navigation. Icon colors and sizes come from `config.py` (`ICON_COLORS` derived values, `ICON_SM/MD/LG`, `ICON_STROKE` — Batch 1). No icon dependency in `requirements.txt` (`QtSvg` ships with PySide6).

## Splash screen — only if enabled in Phase 3

No dedicated batch. Deliver, per `@rules/splash.md`: `SPLASH_MIN_DURATION_MS` + `SPLASH_COLORS` in `config.py` (**Batch 1**), `views/splash_screen.py` (views batch), and the `main.py` orchestration (last batch — `create_splash` before `MainWindow`, `splash.finish(window)` after the min duration). Splash colors are a documented `config.py` exception (like `ICON_COLORS`), painted programmatically. The splash icon is the application icon (see **Application icon** in the last batch). It counts toward the size, not a separate batch.

## Seed script — only if DB ≠ none (Phase 1)

If a database was selected, deliver a standalone seed script `scripts/seed.py` that inserts a coherent demo dataset:

- Uses `models/db.py` (`get_connection()`) and the business models — never raw SQL outside `models/`.
- Coherent, FK-respecting data (~5-15 rows per entity), realistic values in the user's language, parents before children.
- Idempotent: insert only if the target tables are empty (count check first); re-running must not duplicate rows.
- Run instruction added to the README: `python scripts/seed.py`. Never called from `main.py`.

**No dedicated batch**: `scripts/seed.py` ships inside the **last code batch** (the one already carrying `main.py` + `utils/` + root configs — `@rules/mvc.md` batch tables), before the tests batch when both apply. The announced batch total stays the calibration count (`## CALIBRATION` in `CLAUDE.md`). See `@rules/db.md`.

## Test batch — only if Phase 1 tests = Yes

Announce `Batch [final]/[total] — tests/`. Deliver `tests/` mirroring the source structure (`@rules/tests.md`: mocked-controller pattern, qtbot smoke views, no `time.sleep`/`assert True`/network/prod-DB), then append the pytest instructions to the README. `requirements-dev.txt`, delivered with the last code batch, already carries pytest + pytest-qt.

## Final delivery summary

Once the last batch (plus the tests batch if any) is delivered, close Phase 5 with a **delivery summary** in the user's language. **Make every file and the project folder a clickable Markdown link** `[label](path)`, each path pointing to the real on-disk location under the project root (relative to the project root, or absolute if the project root lies outside the current workspace). **Valid link syntax (mandatory)**: a Markdown link destination cannot contain spaces unless wrapped in angle brackets. When the path contains spaces (typical of absolute Windows paths), wrap the destination in `<…>` and use forward slashes, e.g. `[README.md](<E:/Informatique/1-projects/.../my-app/README.md>)`. Without spaces, a plain relative path is fine. List:

- **Project folder** — the project root (clickable).
- **README.md** — how to run, stack, tree, conventions (clickable).
- **Generated `CLAUDE.md`** — the app identity for future sessions (clickable).
- **Documentation — phase specs** — one clickable link each: `docs/specs/01-scoping.md`, `docs/specs/02-featuring.md`, `docs/specs/03-surfaces.md`, `docs/specs/04-architect.md`, plus the delivery baseline `docs/sessions/SESSION_[app_name]_S0.md`.
- **How to run** — the key commands (also in the README):

  ```
  python -m venv .venv ; .venv\Scripts\activate
  pip install -r requirements.txt -r requirements-dev.txt
  python main.py
  ```

  (+ `python scripts/seed.py` if a DB was selected; `pytest` if tests enabled.)

- **Maintenance & release** — after delivery: `/python-load-project` first, then `/python-add-feature` · `/python-fix-issue` · `/python-refactor-code` to change it, `/python-run-tests` to verify, and `/python-release` to publish a version (it turns the accumulated `[Unreleased]` changelog into a dated version and raises the number). The same reminder is recorded in the generated `CLAUDE.md`.

The summary points to the documents; it does not restate them.

## Post-delivery adjustments

- Before the delivery summary: fix a discrepancy in place (affected file + direct dependencies, full rewrite via `Write`, never a partial diff), then the cleanup report (`@rules/mvc.md`) and the offer `Do you want to remember this point? /python-save-memory`.
- After the delivery summary, Phase 5 is closed: route any change to `/python-fix-issue` or `/python-add-feature`, which record it under `[Unreleased]` in `docs/release/CHANGELOG.md` and refresh the README when needed.
