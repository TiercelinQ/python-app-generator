# Strict MVC rules

## Separation of responsibilities

- `models/`: business logic, data access. Never PySide6 except `QObject`/`Signal`.
- `views/`: PySide6 widgets only. No business logic. Emit signals.
- `controllers/`: connect View signals → Model. No layout.
- Unidirectional imports: Controller → Model + View. Never Model → View.
- One entity = one file. Constants in `config.py`.

## Mandatory structure

```
main.py                    # Entry point: setup_logging, lock, migrations, QApplication, apply_theme, MainWindow, excepthook - @references/rules/logging.md, @references/rules/errors.md
config.py                  # Application constants - @references/rules/config.md
requirements.txt           # Runtime dependencies (loose floors) - @references/rules/config.md
requirements-dev.txt       # Always: ruff, mypy (+ pytest, pytest-qt if tests; pyinstaller if packaging) - @references/rules/config.md
pyproject.toml             # ruff / mypy / pytest configuration - @references/rules/config.md
build.spec                 # If packaging (Phase 1) - @references/rules/config.md
.gitignore                 # Repo hygiene (plan task T1) - @references/rules/config.md
README.md
docs/
└── specs/                 # Generation specs (user's language): 01-scoping ... 04-architect

resources/
├── styles_light.qss       # Light sheet - @references/rules/qss.md
├── styles_dark.qss        # Dark sheet - @references/rules/qss.md
├── icon.ico               # If an icon is defined (Phase 1 or Phase 3 splash) - @references/rules/config.md
├── icons/                 # Vendored Lucide SVGs, only the icons the app uses - design-system.md §10
└── i18n/                  # If i18n: app_fr.ts / app_en.ts + compiled .qm - @references/rules/i18n.md

scripts/
├── seed.py                # If DB ≠ none - @references/rules/db.md
├── i18n_update.ps1        # If i18n - @references/rules/i18n.md
├── i18n_compile.ps1       # If i18n - @references/rules/i18n.md
└── build.ps1              # If packaging - @references/rules/config.md

models/
├── __init__.py
├── exceptions.py          # Named business exceptions (+ SfCliNotFoundError/SfCommandError if sf)
├── db.py                  # Single DB access point (if DB = SQLite/PostgreSQL) - @references/rules/db.md
├── migrations.py          # Versioned migrations (if DB = SQLite/PostgreSQL) - @references/rules/db.md
├── sf_cli.py              # sf runner + typed helpers (if Salesforce CLI) — @references/rules/sf-cli.md
└── [entity]_model.py      # One file per entity

views/
├── __init__.py
├── main_window.py         # Main window (topbar, global layout) (default pattern — layout.md §12)
├── base.py                # Frame (WA_StyledBackground), Button (TabFocus), IconButton, FittedList, SelectionBarDelegate, make_sortable - design-system.md §7, §8, §11, layout.md §8
├── overlays.py            # ModalDialog (QDialog) and Drawer (focus trap, InertScope) + danger-toast Alert event - layout.md §6, §8, design-system.md §12
├── toast_manager.py       # Toast system
├── sliding_underline.py   # Signature underline widget (if the composition has tabs/horizontal nav) — design-system.md §8
├── splash_screen.py       # QSplashScreen factory (if splash enabled) — @references/rules/splash.md
├── org_manager_view.py    # Org Manager QTreeView (if Salesforce CLI) — @references/rules/sf-cli.md
└── [entity]_view.py       # One file per view

controllers/
├── __init__.py
├── org_manager_controller.py  # Org Manager wiring (if Salesforce CLI) — @references/rules/sf-cli.md
└── [entity]_controller.py # One file per entity

utils/
├── helpers.py             # Pure functions only — zero PySide6, zero business logic
├── styles.py              # apply_theme (Fusion + color scheme + QPalette + sheet), build_palette, load_stylesheet, icon_file - design-system.md §2, §10
├── a11y.py                # InertScope (Qt has no inert) - design-system.md §12
├── logger.py              # Logging configuration, setup_logging() - @references/rules/logging.md
├── resource_path.py       # PyInstaller sys._MEIPASS helper (if packaging) - @references/rules/config.md
└── icons.py               # Lucide SVG → themed QIcon helper — design-system.md §10

tests/                     # If tests enabled in Phase 1 — see @references/rules/tests.md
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

## Main entry init order

`main.py` follows this strict order: `setup_logging()` → single-instance lock via `QLockFile` (second instance → one-line message + exit before any write, `@references/rules/security.md §4`) → `run_migrations()` (if DB) → `QApplication` → `config.ANIMATIONS_ENABLED = animations_enabled()` → `apply_theme(app, theme)` from `utils/styles.py` (Fusion, color scheme, `QPalette`, complete sheet; `theme` = saved preference, else the OS theme, `@references/rules/qss.md`) → `app.setWindowIcon(...)` (if icon defined, `@references/rules/config.md`) → `install_translator(app)` (if i18n) → `create_splash(theme)` + `splash.show()` (if splash enabled) → `MainWindow` → `install_excepthook(window)` → center the window on the primary screen (`frame = window.frameGeometry(); frame.moveCenter(window.screen().availableGeometry().center()); window.move(frame.topLeft())`; a saved position from the persisted-position preference, when enabled, takes precedence over centering) → `window.show()` → `QTimer.singleShot(SPLASH_MIN_DURATION_MS, lambda: splash.finish(window))` (if splash) → `app.exec()`. See `@references/rules/splash.md`.

## Delivery order

Phase 5 delivers the tree above through the creation plan, not by layer: T1 foundations, T2 application core, one task per option (Salesforce CLI, splash screen), then one task per feature end to end (model, view + QSS rules + icons, controller, tests). Order, work-order anatomy and the place of each conditional file: `@references/rules/plan.md` § 5. Each file is delivered as a complete, self-contained block; tasks chain without confirmation.

### Content of the `utils/` folder

- `utils/helpers.py` - pure functions (formatting, validation, JSON, and the OS reduced-motion probe `animations_enabled()`, `design-system.md §6`: `ctypes`, Windows only, no PySide6)
- `utils/logger.py` — logging configuration (see `@references/rules/logging.md`)
- `utils/icons.py` — Lucide SVG → themed `QIcon` helper (`design-system.md §10`)
- `utils/styles.py` - the single theme entry point: `apply_theme(app, theme)` calls `setStyle("Fusion")`, `styleHints().setColorScheme(...)`, `setPalette(build_palette(theme))` from `config.NATIVE_PALETTE`, then `setStyleSheet(load_stylesheet(theme))`; `load_stylesheet` substitutes the `{{icon:NAME:KEY}}` placeholders with recolored SVG files (`icon_file()`); PySide6 allowed, no business logic (`design-system.md §2, §10`)
- `utils/a11y.py` - `InertScope`, the focus-policy substitute for `inert` behind the drawer (`design-system.md §12`)
- `utils/resource_path.py` — PyInstaller `sys._MEIPASS` helper (if packaging opt-in)

> **Icons and theme (always)** - `utils/icons.py`, `utils/styles.py`, `utils/a11y.py`, `views/base.py`, `views/overlays.py` and the vendored Lucide SVGs (`resources/icons/*.svg`, only the icons the app uses) are part of the application core (plan task T2); `views/sliding_underline.py` too when the retained composition has tabs / horizontal navigation. Item views that host widgets (sidebar, master list) use `FittedList` from `views/base.py`.

> **Data tables** - every data `QTableView` is wired by `make_sortable` from `views/base.py`, the single sort implementation (`layout.md` §8): `make_sortable(view: QTableView, model: QAbstractItemModel, unsortable: frozenset[int] = frozenset()) -> QSortFilterProxyModel`. It wraps `model` in a `QSortFilterProxyModel` subclass with `setSortRole(Qt.ItemDataRole.UserRole)` whose `sort()` ignores the `unsortable` columns (the actions column), sets the proxy on the view, calls `view.setSortingEnabled(True)` then `view.horizontalHeader().setSortIndicator(-1, Qt.SortOrder.AscendingOrder)` so the table starts unsorted, and returns the proxy (selection and row lookups go through `proxy.mapToSource`). Every item of a data column stores its typed value in `UserRole` (`int`, `float`, `datetime`, or the text of a text column), so numbers sort as numbers. A view never re-implements sorting.

## Anti-patterns — what NOT to do (MVC)

- **Do not** import a View from a Model, or call `show_toast` / touch a widget from a Model. Models are PySide6-free except `QObject`/`Signal`.
- **Do not** put business logic or data access in a View or a Controller. Views render and emit signals; controllers wire and intercept; logic lives in models.
- **Do not** propagate a business exception out of the controller — intercept it and call `view.show_toast(...)` (see `@references/rules/errors.md`).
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

Detailed in `@references/rules/verification.md`. Key points: MVC responsibilities respected (zero business logic or data access in a view/controller, zero PySide6 widget in a model beyond `QObject`/`Signal`); imports unidirectional (Controller → Model + View, never Model → View); signals/slots consistent (every connected signal has a slot, every slot is connected); `utils/helpers.py` limited to pure functions (plus `animations_enabled()`); theme applied only through `utils/styles.py` `apply_theme`; shared constants promoted to `config.py`; architectural contract (`docs/specs/04-architect.md`) respected. Run silently after every sub-task; cross-file checks at the end of the plan.
