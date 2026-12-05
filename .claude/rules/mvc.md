# Strict MVC rules

## Separation of responsibilities

- `models/`: business logic, data access. Never PySide6 except `QObject`/`Signal`.
- `views/`: PySide6 widgets only. No business logic. Emit signals.
- `controllers/`: connect View signals → Model. No layout.
- Unidirectional imports: Controller → Model + View. Never Model → View.
- One entity = one file. Constants in `config.py`.

## Mandatory structure

```
main.py                    # Entry point: setup_logging, lock, migrations, QApplication, apply_theme, MainWindow, excepthook - @rules/logging.md, @rules/errors.md
config.py                  # Application constants - @rules/config.md
requirements.txt           # Runtime dependencies (loose floors) - @rules/config.md
requirements-dev.txt       # Always: ruff, mypy (+ pytest, pytest-qt if tests; pyinstaller if packaging) - @rules/config.md
pyproject.toml             # ruff / mypy / pytest configuration - @rules/config.md
build.spec                 # If packaging (Phase 1) - @rules/config.md
.gitignore                 # Repo hygiene (delivered last batch) - @rules/config.md
README.md
docs/
└── specs/                 # Generation specs (user's language): 01-scoping ... 04-architect

resources/
├── styles_light.qss       # Light sheet - @rules/qss.md
├── styles_dark.qss        # Dark sheet - @rules/qss.md
├── icon.ico               # If an icon is defined (Phase 1 or Phase 3 splash) - @rules/config.md
├── icons/                 # Vendored Lucide SVGs, only the icons the app uses - design-system.md §10
└── i18n/                  # If i18n: app_fr.ts / app_en.ts + compiled .qm - @rules/i18n.md

scripts/
├── seed.py                # If DB ≠ none - @rules/db.md
├── i18n_update.ps1        # If i18n - @rules/i18n.md
├── i18n_compile.ps1       # If i18n - @rules/i18n.md
└── build.ps1              # If packaging - @rules/config.md

models/
├── __init__.py
├── exceptions.py          # Named business exceptions (+ SfCliNotFoundError/SfCommandError if sf)
├── db.py                  # Single DB access point (if DB = SQLite/PostgreSQL) - @rules/db.md
├── migrations.py          # Versioned migrations (if DB = SQLite/PostgreSQL) - @rules/db.md
├── sf_cli.py              # sf runner + typed helpers (if Salesforce CLI) — @rules/sf-cli.md
└── [entity]_model.py      # One file per entity

views/
├── __init__.py
├── main_window.py         # Main window (topbar, global layout) (default pattern — layout.md §12)
├── base.py                # Frame (WA_StyledBackground), Button (TabFocus), IconButton, FittedList, SelectionBarDelegate - design-system.md §7, §8, §11
├── overlays.py            # ModalDialog (QDialog) and Drawer (focus trap, InertScope) + danger-toast Alert event - layout.md §6, §8, design-system.md §12
├── toast_manager.py       # Toast system
├── sliding_underline.py   # Signature underline widget (if the composition has tabs/horizontal nav) — design-system.md §8
├── splash_screen.py       # QSplashScreen factory (if splash enabled) — @rules/splash.md
├── org_manager_view.py    # Org Manager QTreeView (if Salesforce CLI) — @rules/sf-cli.md
└── [entity]_view.py       # One file per view

controllers/
├── __init__.py
├── org_manager_controller.py  # Org Manager wiring (if Salesforce CLI) — @rules/sf-cli.md
└── [entity]_controller.py # One file per entity

utils/
├── helpers.py             # Pure functions only — zero PySide6, zero business logic
├── styles.py              # apply_theme (Fusion + color scheme + QPalette + sheet), build_palette, load_stylesheet, icon_file - design-system.md §2, §10
├── a11y.py                # InertScope (Qt has no inert) - design-system.md §12
├── logger.py              # Logging configuration, setup_logging() - @rules/logging.md
├── resource_path.py       # PyInstaller sys._MEIPASS helper (if packaging) - @rules/config.md
└── icons.py               # Lucide SVG → themed QIcon helper — design-system.md §10

tests/                     # If tests enabled in Phase 1 — see @rules/tests.md
├── __init__.py
├── conftest.py
├── test_helpers.py
├── models/
├── controllers/
└── views/
```

## utils/helpers.py — allowed content only

- Date, number, string formatting.
- Data validation (email, numeric…).
- JSON file read/write (preferences).
- Generic conversion functions.
- `animations_enabled()`: the OS "Show animations" probe read once at startup into `config.ANIMATIONS_ENABLED` (`design-system.md §6`); no PySide6, no business logic.

## Batch delivery

### Without tests (Phase 1 tests = No)

**Small project (3 batches):**

| Batch | Content                                                                          |
| ----- | -------------------------------------------------------------------------------- |
| 1     | `config.py` + `models/` (including `db.py` and `migrations.py` if DB)             |
| 2     | `views/` + `controllers/`                                                         |
| 3     | `main.py` + `utils/` + `resources/styles_*.qss` + `requirements.txt` + `requirements-dev.txt` + `pyproject.toml` + `.gitignore` + instructions |

**Medium / Large project (4 batches):**

| Batch | Content                                                                          |
| ----- | -------------------------------------------------------------------------------- |
| 1     | `config.py` + `models/` (including `db.py` and `migrations.py` if DB)             |
| 2     | `views/`                                                                          |
| 3     | `controllers/`                                                                   |
| 4     | `main.py` + `utils/` + `resources/styles_*.qss` + `requirements.txt` + `requirements-dev.txt` + `pyproject.toml` + `.gitignore` + instructions |

### With tests (Phase 1 tests = Yes)

**Small project (4 batches):**

| Batch | Content                                                                          |
| ----- | -------------------------------------------------------------------------------- |
| 1     | `config.py` + `models/`                                                          |
| 2     | `views/` + `controllers/`                                                         |
| 3     | `main.py` + `utils/` + `resources/styles_*.qss` + `requirements.txt` + `requirements-dev.txt` + `pyproject.toml` + `.gitignore` + instructions |
| 4     | `tests/` + pytest instructions                                                   |

**Medium / Large project (5 batches):**

| Batch | Content                                                                          |
| ----- | -------------------------------------------------------------------------------- |
| 1     | `config.py` + `models/`                                                          |
| 2     | `views/`                                                                          |
| 3     | `controllers/`                                                                   |
| 4     | `main.py` + `utils/` + `resources/styles_*.qss` + `requirements.txt` + `requirements-dev.txt` + `pyproject.toml` + `.gitignore` + instructions |
| 5     | `tests/` + pytest instructions                                                   |

> **Salesforce CLI integration (if Phase 1 = Yes)** — no dedicated batch. `sf_cli.py` (runner + helpers) ships in **Batch 1** with `config.py` + `models/`; `org_manager_view.py` ships with the views batch; `org_manager_controller.py` ships with the controllers batch. It counts toward the size (`## CALIBRATION` in `CLAUDE.md`). See `@rules/sf-cli.md`.

> **Splash screen (if Phase 3 = Yes)** — no dedicated batch. `SPLASH_MIN_DURATION_MS` + `SPLASH_COLORS` ship in `config.py` (**Batch 1**); `views/splash_screen.py` ships with the views batch; the `main.py` orchestration ships in the last batch. It counts toward the size. See `@rules/splash.md`.

### Content of the `utils/` folder

- `utils/helpers.py` - pure functions (formatting, validation, JSON, and the OS reduced-motion probe `animations_enabled()`, `design-system.md §6`: `ctypes`, Windows only, no PySide6)
- `utils/logger.py` — logging configuration (see `@rules/logging.md`)
- `utils/icons.py` — Lucide SVG → themed `QIcon` helper (`design-system.md §10`)
- `utils/styles.py` - the single theme entry point: `apply_theme(app, theme)` calls `setStyle("Fusion")`, `styleHints().setColorScheme(...)`, `setPalette(build_palette(theme))` from `config.NATIVE_PALETTE`, then `setStyleSheet(load_stylesheet(theme))`; `load_stylesheet` substitutes the `{{icon:NAME:KEY}}` placeholders with recolored SVG files (`icon_file()`); PySide6 allowed, no business logic (`design-system.md §2, §10`)
- `utils/a11y.py` - `InertScope`, the focus-policy substitute for `inert` behind the drawer (`design-system.md §12`)
- `utils/resource_path.py` — PyInstaller `sys._MEIPASS` helper (if packaging opt-in)

> **Icons and theme (always)** — `utils/icons.py` and `utils/styles.py` ship with the `utils/` batch, `utils/a11y.py` too, and the vendored Lucide SVGs (`resources/icons/*.svg`, only the icons the app uses) ship with the resources batch (alongside `styles_*.qss`). `views/base.py` and `views/overlays.py` ship with the views batch; `views/sliding_underline.py` ships with the views batch when the retained composition has tabs / horizontal navigation. Item views that host widgets (sidebar, master list) use `FittedList` from `views/base.py`.

### Format

Announcement format: `Batch N/[total] — [content]`
Each file delivered as a complete, self-contained block.
**Automatic chaining** between batches — no confirmation requested.
The user can interrupt at any time.
If the user reports an anomaly after a batch: free invocation of any correction command.

## Anti-patterns — what NOT to do (MVC)

- **Do not** import a View from a Model, or call `show_toast` / touch a widget from a Model. Models are PySide6-free except `QObject`/`Signal`.
- **Do not** put business logic or data access in a View or a Controller. Views render and emit signals; controllers wire and intercept; logic lives in models.
- **Do not** propagate a business exception out of the controller — intercept it and call `view.show_toast(...)` (see `@rules/errors.md`).
- **Do not** put PySide6, business logic, or data access in `utils/helpers.py` — pure functions only.
- **Do not** spread one entity across more files than `model + view + controller`. If it grows, that is a contract change → declare the deviation (Phase 4 protocol).
- **Do not** hardcode a shared constant in one layer — promote it to `config.py`.

## Anomaly resolution — cleanup protocol

As soon as the definitive solution is identified and delivered:

```
Anomaly resolved. Elements to remove from the previous attempts:

File [name]:
- [line / block / import / objectName to delete]
```

Cover all affected files. Then offer: "Do you want to remember this point? `/python-save-memory`"

## Post-delivery adjustments

Isolated fix on the affected file + its direct dependencies. Deliver the complete fixed file (full rewrite via `Write`, never a partial diff).

## Integrity verification

Detailed in `@rules/verification.md`. Key points: MVC responsibilities respected (zero business logic or data access in a view/controller, zero PySide6 widget in a model beyond `QObject`/`Signal`); imports unidirectional (Controller → Model + View, never Model → View); signals/slots consistent (every connected signal has a slot, every slot is connected); `utils/helpers.py` limited to pure functions (plus `animations_enabled()`); theme applied only through `utils/styles.py` `apply_theme`; shared constants promoted to `config.py`; architectural contract (`docs/specs/04-architect.md`) respected. Run silently every batch; cross-file checks on the last batch.
