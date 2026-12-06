# Verification rules — single source of truth

> Centralized, reusable verification for the whole framework. Referenced by `/python-p5-development`, `/python-add-feature`, `/python-fix-issue`, `/python-refactor-code`, `/python-migrate-design`, `/python-release`, `/python-load-project`, and `/python-run-tests`, and by the `python-executor` agent - never duplicated in those skills.
> Two parts: **executable verification** (run real commands) and **static integrity** (read the code). Run silently; report only on a discrepancy.

---

## A. Executable verification (run the commands)

When the environment allows it (Python + venv available), these commands are **mandatory** and a failure is **blocking** — do not mark work as done while any of them fails. Run them in order:

```
python -m venv .venv ; .venv\Scripts\activate    # Windows
pip install -r requirements.txt -r requirements-dev.txt   # dev file: ruff, mypy (+ pytest if tests)
ruff check .                                      # lint — clean
ruff format --check .                             # format — clean
mypy .                                            # type-check (strict) — clean
pytest                                            # ONLY if tests enabled in Phase 1 — exit code 0
python main.py                                    # smoke launch (manual — confirm no startup crash)
```

### Quick and full verification

| Level | Commands | When |
| ----- | -------- | ---- |
| Quick | `ruff check .` + `ruff format --check .` + `mypy .` | End of every parent task of a plan, from T2 of the creation plan on (`@references/rules/plan.md`). Blocking. |
| Full | venv + `pip install -r requirements.txt -r requirements-dev.txt`, `ruff check .`, `ruff format --check .`, `mypy .`, `pytest` (if tests), `python main.py` (smoke launch) | End of a plan, and right after a parent task that touches the dependencies or the tooling configuration (`requirements*.txt`, `pyproject.toml`, `build.spec`). T1 of the creation plan runs the venv and `pip install` only. |

Cadence inside a plan: the static read-through of §B after every sub-task (items 1 to 8 and the matching per-domain checks), the quick verification at the end of every parent task, the full verification as above. Outside a plan (`/python-run-tests`, release), run the full verification.

Rules:
- A non-zero exit or any reported error is a failure → fix the root cause, do not silence the rule. Re-run until clean.
- **`pytest`**: run only if `tests/` exists (Phase 1 tests = Yes). **Do not create a test suite if the project has none** — the default verification is ruff + mypy + smoke launch.
- `ruff`/`mypy` available via `requirements-dev.txt`; if absent, install them or fall back to the static read-through and tell the user.
- If Python/venv is **not** available in the environment, say so explicitly, fall back to the static checks below, and list the commands the user must run themselves. Never claim a clean type-check you could not run.
- Quote the relevant command output as proof when reporting completion.
- The generated app ships a `.claude/settings.json` (deny guards on secrets/artifacts + a `Stop` hook running `ruff check .`). These enforce the rules automatically in later maintenance sessions but **do not replace** this checklist.

---

## B. Static integrity (read the code)

Points 4, 6, 7, 8, 13, 14 and the logging and DB checks are first passed through the generator's `scripts/static-checks.mjs` when Node is available (`/python-p5-development`, `/python-add-feature`, `/python-fix-issue`). Its findings are read like any other; the tolerated cases stay judged by reading.

### Every sub-task / every change
1. Valid Python syntax.
2. Imports: all used, none missing, MVC separation respected (Controller → Model + View; never Model → View).
3. MVC responsibilities respected (zero business logic in view/controller, zero UI in model). See `@references/rules/mvc.md` anti-patterns.
4. Zero `# TODO`, zero unjustified `pass`, zero unjustified `any`/untyped public API.
5. Python 3.12+ · PySide6 stable · zero PySide2 or PyQt API.
6. `design-system.md` compliance + the composition validated in `docs/specs/03-surfaces.md`/`04-architect.md` + the retained `layout.md` specs (toasts, modals, and the data-table sort of `layout.md` §8: every data `QTableView` is wired by `make_sortable` (proxy with `sortRole = Qt.UserRole`, `setSortingEnabled(True)`, starts unsorted) and every data-column item stores its typed value in `UserRole`; only the actions column is exempt): zero hardcoded visual value in Python, every styled widget has an `objectName` or a dynamic property (followed by `repolish`), the theme applied only through `apply_theme`, focus ring never removed (`Qt.TabFocus` on buttons and tab bars), no selected or status state carried by color alone, custom `QWidget` subclasses set `WA_StyledBackground`. See `@references/rules/qss.md` anti-patterns.
7. Errors: business exceptions raised in models, caught in controllers, surfaced via `show_toast`; no `QMessageBox`/inline banner; `sys.excepthook` installed. See `@references/rules/errors.md`.
8. Security: no hardcoded secret; SQL 100% parameterized; user paths resolved + bounded; no `shell=True`/`eval`/`exec` on untrusted input. See `@references/rules/security.md`.

### End of plan only - cross-file
9. All inter-layer imports resolved.
10. Signals/slots consistent (every connected signal has a slot, every slot is connected).
11. Architectural contract (`docs/specs/04-architect.md`) respected - every file matches the locked contract, or a declared+validated deviation exists. Same for the solution design (`docs/specs/05-solution-design.md`): every signature, input validation, error case and toast matches it.
12. Zero hardcoded visual value in Python; `README.md` generated and complete.
13. `docs/release/CHANGELOG.md` present, Keep a Changelog-shaped (English), and its top released version equals `config.py` `APP_VERSION`. See `@references/rules/versioning.md`.
14. `.gitignore` present at the project root and correct (`@references/rules/config.md` `## .gitignore`): ignores the Python build outputs (`__pycache__/`, `*.py[cod]`, `.venv/`, `venv/`, the anchored `/dist/` + `/build/`, `*.egg-info/`), `.env`, the anchored app runtime data (`/data/`, `/logs/`, `/preferences.json`), `tasks/`, `.claude/settings.local.json` + `.claude/agent-memory/`, and `docs/specs/`; **never** ignores `docs/release/CHANGELOG.md`, `.claude/settings.json`, the generated `CLAUDE.md`, `tests/`, or `scripts/`. Verify with `git add -A` + `git status`, not only `git check-ignore` (the negation rules mislead it).
15. The plan being executed (`docs/plans/`, `@references/rules/plan.md`) has every box ticked, an empty `Blocked` section and `Status: done`; every delivered file traces to a ticked sub-task.

### Per-domain (conditional — see the matching rule for detail)
- **DB** (`@references/rules/db.md`): `models/db.py` + `models/migrations.py` present and called in `main.py` before the MainWindow; `config.DB_SCHEMA_VERSION` == `max(MIGRATIONS.keys())`; no `connect` outside `db.py`; SQL 100% parameterized.
- **sf-cli** (`@references/rules/sf-cli.md`): if enabled, all `sf` calls via `models/sf_cli.py` `subprocess.run` with an args list (no `shell=True`, no spawn in a view/controller); `sf` resolved via `shutil.which`/`config.SF_CLI_PATH`; `SfCliNotFoundError` + `SfCommandError` defined in `models/exceptions.py` and mapped to a danger toast by the controller; no token stored/logged; Org Manager controller validates input and refreshes the view.
- **i18n** (`@references/rules/i18n.md`): `resources/i18n/app_{fr,en}.{ts,qm}` present; no hardcoded French string in `views/`; `QTranslator` installed before the MainWindow.
- **logging** (`@references/rules/logging.md`): `utils/logger.py` conforming; `setup_logging()` first line of `main.py`; no `print(` in source folders; non-re-raising `except` calls `logger.exception(...)`.
- **splash** (`@references/rules/splash.md`): if enabled, `views/splash_screen.py` present (PySide6 only, no business logic); `SPLASH_MIN_DURATION_MS` + `SPLASH_COLORS` in `config.py`; `create_splash` called in `main.py` before `MainWindow`, dismissed via `splash.finish(window)` after the min duration; splash colors read from `config.SPLASH_COLORS` (no hardcoded value in the view); icon resolved to `resources/icon.ico` or text-only fallback.
- **tests** (`@references/rules/tests.md`): each source module has its matching test file (Phase 4 mapping); `pytest` exit 0; `requirements-dev.txt` present.
- **versioning** (`@references/rules/versioning.md`): `docs/release/CHANGELOG.md` present and English; top released version == `config.py` `APP_VERSION`; maintenance changes recorded under `[Unreleased]` in the right category; after `/python-release`, `[Unreleased]` reset empty and the cut block carries the right version + date.

---

## C. Reporting

- All clean → one short confirmation line in the user's language (no full recap of the checklist).
- Any discrepancy → name the file, the failing check (§A command output or §B item number), and the fix applied or proposed.
- Verification that could not be run (no env) → state it plainly and list the commands the user must run.
