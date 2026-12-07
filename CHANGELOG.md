# Changelog

All notable changes to this generator are documented in this file.
The format is based on Keep a Changelog, and this project adheres to Semantic Versioning.
(This is the changelog of the **generator** itself, distinct from the `docs/release/CHANGELOG.md` of each generated app.)

## [3.4.0] - 2026-12-07
### Added
- `python-add-feature`, `python-fix-issue` and `python-refactor-code` call the `python-design-reviewer` agent once, after writing the plan and before its validation (the reduced skeleton of a small fix is not reviewed). A correction that changes the contract or the design goes back to the diff validation or the deviation protocol.
- `README.md` and `GUIDE.md` list `.claude/agents/` (executor and reviewer) and every script of `.claude/scripts/`.

### Changed
- `python-design-reviewer`: reviews creation and maintenance plans. For a maintenance plan it reads `04-architect.md` § 1, the § 1 and `F<n>` entry of `05-solution-design.md` cited by the plan, and the outline (`outline.py`) of the existing code the plan calls, to check that it exists with the expected signature.

## [3.3.0] - 2026-12-07
### Added
- `.claude/agents/python-design-reviewer.md`: read-only Sonnet agent that `python-p4-architect` calls once, after writing the creation plan and before validation 2/2. It reviews `05-solution-design.md` and the plan for signatures the tooling would refuse and for anything the executor would have to guess; a correction that changes `04` or `05` goes back to validation 1/2.
- `references/rules/plan.md` § 4: "Signature check" bullet (no name refused by the ruff selection, such as E741 `l`/`O`/`I`; no `NamedTuple` field named `index` or `count`; every constructor written out, application core of T2 included; every public signature annotated). Cited by `python-p4-architect` for the signatures of the solution design.
- `.claude/scripts/read-section.mjs`: prints only the requested Markdown sections of a file (plan task, design entry, rule section, standards entry), several per call, and ignores `#` lines inside code blocks. Byte-identical to the electron copy.
- `.claude/scripts/outline.py`: prints the public outline of Python modules (classes, Qt signals, signatures, constants, first docstring line), without bodies.

### Changed
- `python-executor`: reads the plan task, the design entries and the cited sections through `read-section.mjs`, and code it uses without modifying it through `outline.py`, instead of whole files (fallback: `Read` when a script cannot run). A file to modify is opened with the `Read` tool before any `Edit`. Measured on the transcripts of one generated app (whole-file reads, 9 failed `Edit` calls); the gain on a new generation is not measured yet.

## [3.2.0] - 2026-12-06
### Added
- `make_sortable` in `views/base.py` (`references/rules/mvc.md`): the single sort implementation of every data table (`layout.md` §8), proxy sorting on `UserRole`, unsorted at start, actions column excluded. `python-p4-architect` records the sort type of each column and cites `layout.md` §8 in `Apply`; `verification.md` §B.6 checks it.
- `standards/stdlib-sqlite-subprocess.md`: STD-08 (launching a `.cmd` file with `subprocess`).

### Changed
- Rules moved from `.claude/rules/` to `.claude/references/rules/`: Claude Code loads `.claude/rules/` at session start, so the rules are now read on demand as `CLAUDE.md` states. Every reference is rewritten `@references/rules/<file>.md`; the `python-executor` agent reads a rule cited by its former path in an older plan from the new folder.
- `python-run-tests` (`run-verification.mjs`), `python-release` (`bump-release.mjs`, read-only then apply), `python-p5-development`, `python-add-feature` and `python-fix-issue` (`static-checks.mjs` before the §B read-through; `search-sf-catalog.mjs` in `python-add-feature`) call the `.claude/scripts/`, with the manual procedure as fallback when Node is absent or a script exits 4. `verification.md` §B names the points `static-checks.mjs` covers. Tried on fixtures, not on a generated app.

### Fixed
- `sf` runner (`references/rules/sf-cli.md`): the npm `sf.cmd` shim is launched through `cmd.exe` with its arguments escaped like `cross-spawn` (double escaping for `.cmd`/`.bat`), `shell=False` kept; `sf.exe` is no longer recommended. `security.md` §5, `errors.md`, `config.md`, `python-fix-issue` and `python-generate-readme` aligned.

## [3.1.0] - 2026-12-06
### Added
- `.claude/standards/`: catalog of official standards, `INDEX.md` plus `pep8-pep257.md` (PEP-01 to PEP-11), `typing.md` (TYP-01 to TYP-08, typing and mypy strict), `pyside6-threads-signals.md` (QT-01 to QT-10) and `stdlib-sqlite-subprocess.md` (STD-01 to STD-07). Each entry quotes its official source page and a check date; the rules win, and an entry already covered by a rule points to it.
- Plan sub-tasks may cite a standards entry in `Apply` (`rules/plan.md` § 4); `python-p4-architect` reads `standards/INDEX.md` and cites the relevant entries; the `python-executor` agent reads only the cited entry.

### Fixed
- `GUIDE.md`: the model column of the commands table now matches the `model:` field of each skill (p1, fix-issue, refactor-code on Opus; release, run-tests, generate-readme on Haiku).

## [3.0.0] - 2026-12-06
### Added
- `.claude/rules/plan.md`: single source of every plan of a generated app. Plans live in `docs/plans/` as `NNN-<type>-<slug>.md` (`create`, `feature`, `fix`, `refactor`; `000` reserved for the creation plan), each sub-task a self-sufficient work order (files, what to implement, rule sections to apply, done-when checks), with ticking, stop conditions and resume.
- `.claude/agents/python-executor.md`: Sonnet sub-agent that executes one parent task of a validated plan to the letter, ticks each sub-task, runs the quick verification and reports; it never guesses a missing decision, it stops.
- `python-p4-architect` writes `docs/specs/05-solution-design.md` (app-wide design + one design entry per feature: components, signatures, inputs and validation, error cases and toasts, data flow, acceptance criteria, tests), locked with the contract, then derives the creation plan `docs/plans/000-create-<app-slug>.md`. Two blocking validations: contract + solution design, then plan.
- `check-contract.mjs` reports a missing `05-solution-design.md` or a missing section 1, section 2 or feature entry.
- `verification.md` §A classifies the commands as quick (ruff + format check + mypy) or full, with their cadence inside a plan; §B checks the solution design and the plan at the end of the plan.

### Changed
- **BREAKING:** batches and calibration are removed (`## CALIBRATION`, the batch tables of `rules/mvc.md`, the tests batch, `Batch N/[total]`). The creation plan runs T1 foundations (`requirements*.txt`, `pyproject.toml`, venv and `pip install`), T2 application core, option tasks, then one task per feature end to end with its tests sub-task.
- `python-p5-development` runs the creation plan through the executor (one call per parent task, no pause, stop only on a blocking condition), then writes the delivery files. The detail it carried moved to the rules: `main.py` init order to `rules/mvc.md` § Main entry init order, foundations and options to `rules/plan.md` § 5.
- `python-add-feature` moves to Opus and designs only: contract diff, design entry in `05`, feature plan, then the executor writes the code. `python-fix-issue` and `python-refactor-code` write a fix or refactor plan and delegate the code to the executor.
- S0 is living: created at the start of Phase 5, rewritten at each new element and each stop, frozen at delivery; Phase 5 resumes from it instead of overwriting it. `python-save-session` template rewritten (active plan and progress, plans list, validated deviations, no calibration); `python-show-state`, `python-load-project` and `python-app` read `docs/plans/`.
- `python-p1-scoping` and `python-p2-featuring` no longer announce a calibration.

## [2.4.0] - 2026-12-05
### Added
- `.claude/scripts/write-delivery-files.mjs` and `.claude/templates/delivery/settings.delivered.json`: Phase 5 writes the delivered `.claude/settings.json` from the template (`--sf` adds `Bash(sf:*)`) instead of copying a JSON block from the skill. Tested on fixtures only.
- `python-p5-development` starts with an entry check: project root, specs `01` to `04` present, locked options read from section 4 of the contract.

### Changed
- `python-p5-development` runs `verification.md` §B after every batch and §A once the dependency manifests (`requirements.txt`, `requirements-dev.txt`, `pyproject.toml`) is delivered (last code batch), then after the tests batch.
- Binding references read by section: `design-system.md` §2, §5, §8, §10, §12 and `layout.md` §5, §6, §8, §12.
- The generated `CLAUDE.md` records `Framework: python v[framework version]`, read from the header of the generator `CLAUDE.md`: the skill no longer changes at each version.
- The contract deviation protocol is stated in the skill; each validated deviation goes to the generated `CLAUDE.md`.
- After the delivery summary, changes go through `/python-fix-issue` or `/python-add-feature`, which keep the changelog and the README up to date.
- The skill no longer copies the `.gitignore` patterns: it points to the `rules/config.md` template.
- The description lists the delivery files.
- `requirements-dev.txt` is always delivered, in the last code batch: ruff and mypy, plus pytest and pytest-qt if tests, pyinstaller if packaging (`rules/config.md`, `rules/mvc.md`, `rules/verification.md`). The tests batch now carries `tests/` only.
- Packaging files (`build.spec`, `scripts/build.ps1`) ship in the last code batch; `rules/config.md` no longer mentions a mini-batch.

### Fixed
- The delivered `Stop` hook ran `ruff check .` while `ruff` was installed only when tests were enabled.
- The application icon chosen in Phase 1 was never copied to `resources/icon.ico`. It is now copied with a shell command, never with `Write` (binary file).
- The framework version of the generated `CLAUDE.md` read 2.3.0 in the template and "currently 2.2.0" in the next sentence.
- The description asked to invoke the skill for each batch, against the automatic chaining.

## [2.3.0] - 2026-12-05
### Added
- `.claude/scripts/check-contract.mjs`: compares the file tree of `docs/specs/04-architect.md` (section 1) with the disk and reports missing and undeclared files (`verification.md` B.11, file part). Tested on fixtures only; no command calls it yet (`PY-007`).
- `python-p4-architect` writes `04-architect.md` with fixed numbered sections (file tree, tokens, test mapping, locked options); the numbers are the anchors read by the script.

### Changed
- `python-p4-architect` reads only the needed sections of the binding references: `design-system.md` §2 to §4 and §13, `layout.md` §1 and §12 (about 122 KB down to 48 KB).
- The contract tree is a `| Path | Role |` table instead of a box-drawing tree.
- The token table examples use `<light>` / `<dark>` placeholders filled from the palette recorded in `01-scoping.md`, instead of the default palette hex values.
- The contract is validated with `AskUserQuestion` (`Validate` / `Adjust`), with an adjustment loop.

### Fixed
- `rules/mvc.md` reference tree listed only `models/`, `views/`, `controllers/`, `utils/` and `tests/`: it now holds `main.py`, `config.py`, `resources/`, `scripts/`, the requirements and tooling files, `models/db.py`, `models/migrations.py`, `utils/logger.py` and `utils/resource_path.py`, so the Phase 4 contract no longer omits them.
- `python-p4-architect` did not handle a missing `01` to `03` spec or an existing `04-architect.md`.

## [2.2.0] - 2026-11-29
### Added
- `python-p2-featuring` checks the v1.0 features against the Phase 1 choices: a library outside the stack or the Salesforce integration can be validated there and is recorded in `01-scoping.md`.
- `python-p3-surfaces` asks which navigation goes with a menu bar or a master-detail, and validates a component library missing from `01-scoping.md`.

### Changed
- `python-p2-featuring` merges prioritization and v1.0 perimeter into one confirmation, and asks every validation with `AskUserQuestion`.
- The requirements sheet template is delimited, carries the technical identifier and reads the runtime from the `## STACK` table.
- `python-p3-surfaces` offers `Both` for the secondary panel, separates form location from action placement, puts the layout defaults first, lists the detail answers and shortcuts in the synthesis, and asks its validation with `AskUserQuestion`.
- The splash icon is a `.ico` file only (`python-p3-surfaces`, `rules/splash.md`).

### Fixed
- `python-p2-featuring` did not handle a missing `01-scoping.md` or an existing `02-featuring.md`.
- The application identifier was only cleared of spaces; accents and punctuation could reach file names.
- `python-p3-surfaces` did not read `01-scoping.md`, went past the `AskUserQuestion` limits, could skip the modal questions and overwrote `03-surfaces.md` without asking.

## [2.1.0] - 2026-11-28
### Added
- `.claude/scripts/derive-palette.py`: derives the accent stops, tinted neutrals, semantic colors and Qt disabled literals from one accent and runs the WCAG AA check. Port of the electron script. Called by `python-p1-scoping` and `python-migrate-design`. Tested against the reference tables of `design-system.md`, not on a generated project.
- `python-p1-scoping` gains an explicit validation step before chaining to Phase 2, and handles an invalid hex, a missing parent folder, an existing `01-scoping.md` and out-of-stack libraries.

### Changed
- `python-p1-scoping` reads the palette options from the catalog of `design-system.md` section 2 instead of listing the names.
- `rules/config.md` and `rules/qss.md` point to `design-system.md` section 2 instead of restating the derivation.

### Fixed
- Derived palettes could fall under the `design-system.md` section 12 thresholds without being reported. Section 2 now states an AA floor for the derived tokens, and the contrast check covers the section 12 pairs. The default palette is unchanged.

## [2.0.0] - 2026-11-22
### Added
- `.claude/scripts/` with four dependency-free Node scripts: `bump-release.mjs` (`config.py` `APP_VERSION`), `run-verification.mjs` (ruff, mypy, pytest), `static-checks.mjs` and `search-sf-catalog.mjs`. Tested on fixtures only, not on a generated project. The commands that could call them are unchanged.

### Changed
- **Major version.** Every skill now carries an `effort` field and a rebalanced `model` (`opus` for `p1-scoping`, `p2-featuring`, `p4-architect`, `fix-issue` and `refactor-code`, `haiku` for `release` and `run-tests`), which changes the cost profile of every command. Values come from the 2026-11-22 cost and quality audit and the Claude Code skill frontmatter documentation.
- `python-show-state` names its sources (the latest `docs/sessions/SESSION_*_S*.md`, then `docs/release/CHANGELOG.md`) instead of risking an invented state.
- `python-p5-development` loads `@rules/readme.md` and writes the delivered `README.md` in English; it reads `design-system.md` and `layout.md` only before the batch that produces UI.
- `python-add-feature` loads `@rules/i18n.md` and `@rules/db.md` only when i18n or a database is enabled; `python-migrate-design` loads `@rules/mvc.md` for the cleanup protocol.
- `python-save-memory` asks the memory category with `AskUserQuestion` instead of a typed A-D choice.
- `python-app` maintenance menu routes `/python-migrate-design` and `/python-generate-readme`; `python-generate-readme` template gains a `## Database schema` section.
- `rules/verification.md` lists the skills that load it (all 8 of them, not 4).

## [1.6.0] - 2026-10-26
### Added
- Theme and accessibility files in the generated tree: `utils/styles.py` (`apply_theme`: Fusion, Qt color scheme, `QPalette`, complete QSS sheet), `utils/a11y.py` (`InertScope`), `views/base.py` (`Frame`, `Button` with keyboard-only focus, `IconButton`, `FittedList`, `SelectionBarDelegate`), `views/overlays.py` (`ModalDialog`, `Drawer`, danger-toast alert event); `NATIVE_PALETTE` and `animations_enabled()`.
- `design-system.md` section 14 lists what QSS cannot do and what to validate on Windows.
- `python-p1-scoping` announces the AA darkening of the accent and derives `bg-panel`, `danger-fill` and the pre-blended `disabled-*` colors.

### Changed
- Design system v2.1 and layout v4.2 replace v2.0 and v4.1: surface ladder with recomputed neutrals; `primary-600` darkened until white text, text on `bg` and text on `primary-50` reach 4.5:1 (default `#4682B4` becomes `#3D729E`); control edge and neutral hover on `border-strong`; 2px `primary` selection bar; focus ring drawn inside the widget (`text` on filled buttons); QSS rules selected by dynamic property.
- `rules/qss.md` rewritten from the design system (no reference sheet was supplied); `rules/config.md`, `rules/splash.md`, `rules/mvc.md`, `rules/verification.md`, `rules/versioning.md` aligned; `main.py` init order goes through `apply_theme`.
- `python-p4-architect`, `python-migrate-design` (target v2.1) updated; `python-load-project` recognizes v2.1, v2.0 and v1.x.
- An app generated on v2.0 is maintained in its own v2.0 conventions: no v2.0 to v2.1 migration path is provided.

## [1.5.0] - 2026-08-01
### Added
- Single-instance lock: `QLockFile` acquired in `main.py` (after `setup_logging()`, before `run_migrations()`) when the app writes data; a second instance logs, prints a one-line message, and exits without touching any file (`rules/security.md §4`).
- `pip-audit` mentioned in the last batch instructions (PyPA dependency-vulnerability check — parity with `npm audit` on the npm stacks, `rules/security.md §6`).
- Phase 5 offers `/python-save-session` between batches when the session is running long or the context is heavily loaded (safety net before saturation; automatic chaining stays the default).
- Phase 2 Step 1 constrains the application name: space-free candidates, a free-typed name is normalized into the technical identifier (`APP_NAME`); the display name (window title, README) may keep spaces and both are recorded when they differ.
- `/python-release` now updates the README title line (`# [APP_NAME] — v[NEW]`) as a targeted edit of that single line; the version-bump trigger is documented in `rules/readme.md`.
- The app-template `.claude/settings.json` deny anchoring is documented as deliberate in Phase 5 ("Deny anchoring" note — no deny may match `docs/release/CHANGELOG.md`).

### Changed
- Phase 5 loads `tests.md` / `i18n.md` / `db.md` only when the matching option is enabled (leaner context on projects without tests/i18n/DB).
- The seed script `scripts/seed.py` ships inside the last code batch — no dedicated seed batch; the announced batch total now always matches the frozen calibration.
- Downstream Phase 1 question numbers removed: conditions now read "if [option] enabled in Phase 1"; the numbers stay in `p1-scoping` only.
- The debug env var name is normalized (`[^A-Z0-9]` → `_`) in `rules/logging.md`, so a hyphenated app name stays shell-usable.
- The CALIBRATION closing paragraph is harmonized across the 5 generators ("the highest criterion wins"; "Salesforce and splash push the size up").

## [1.4.0] - 2026-07-26
### Added
- Phase 5 now writes the delivery baseline session file `docs/sessions/SESSION_<App>_S0.md` automatically at the end of the last batch (`/python-save-session` template, `N = 0`, overwritten if Phase 5 is replayed). Manual `/python-save-session` saves keep numbering from `S1`. The delivery summary links it.

## [1.3.0] - 2026-07-25
### Added
- Generated apps now ship a `.gitignore` at the project root (delivered in the last batch): Python bytecode/build/env outputs (`__pycache__/`, `.venv/`, `/dist/`, `/build/`, `*.egg-info/`, `.env`), Claude Code personal files (`settings.local.json`, `agent-memory/`), `tasks/`, and the private `docs/specs/` — while keeping `docs/release/CHANGELOG.md`, `.claude/settings.json`, the generated `CLAUDE.md`, `tests/`, and `scripts/` tracked. New `## .gitignore` section in `rules/config.md`, a last-batch check in `rules/verification.md`, and a deliverable in `p5-development`.

### Changed
- The generated app `README.md` is now always written in English (public-facing document), regardless of the user's interface language; specs under `docs/specs/` stay in the user's language. New `Language — English` section in `rules/readme.md`, write-point note in `generate-readme`, corrected parenthesis in `rules/versioning.md`.

## [1.2.0] - 2026-07-18
### Added
- Data table (QTableView) columns are sortable ascending and descending (`setSortingEnabled(True)` + native header indicator).
- Main window is centered on the primary screen at launch; a saved window position (restore-position preference) takes precedence.
- Post-delivery reminder: the Phase 5 delivery summary and the generated app `CLAUDE.md` now list the maintenance commands and `/python-release`.

### Changed
- Sidebar (P2) labels word-wrap within the fixed 240px width instead of eliding.
- Phase 1 Salesforce CLI question is shown only when the objective mentions Salesforce (otherwise off, still enabled on explicit request).

## [1.1.0] - 2026-07-17
### Added
- App changelog + SemVer versioning system for generated apps: new `rules/versioning.md`, new `/python-release` skill, and a seeded `docs/release/CHANGELOG.md` (Keep a Changelog, English).
- Maintenance skills (`add-feature`, `fix-issue`, `refactor-code`, `migrate-design`) now record their change under `## [Unreleased]`; `/python-load-project` offers to initialize the changelog retroactively on a legacy app.

### Changed
- `CLAUDE.md`, `p5-development`, `verification.md`, `python-app`, `show-state` updated for the versioning system.

## [1.0.0]
- Unified edition baseline: 5-phase generation pipeline (p1 scoping to p5 development), calibration, strict MVC contract, error contract (named exceptions, toasts), Python/PySide6 security rules, design system v2.0 (depth by stroke, vendored Lucide SVGs), Salesforce `sf` v2 integration, and the maintenance skill set.
