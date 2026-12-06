---
name: python-p4-architect
description: Phase 4 of the Python app generation cycle — complete architectural contract (tree, role of each file, tokens → QSS table, source→test mapping), written to the contract spec and locked after validation.
model: claude-opus-5-5
effort: high
---

# /python-p4-architect — Architectural contract

## Role

Software architect — design the locked structure the whole build will follow.

## Goal

Produce a complete, unambiguous architectural contract that freezes the file tree, QSS mapping, and (if tests) the source→test mapping.

## Deliverable

`docs/specs/04-architect.md` (written in the user's language) — the locked source of truth + on-screen contract.

---

**Phase banner (show first)** — before anything else, output the phase banner as plain Markdown in the user's language, **never inside a code block or fenced block**. Three blocks, each on its own line: (1) H2 heading: Phase 4/5 — Architecture; (2) progress line: Scoping ✓ · Features ✓ · Surfaces ✓ · ▶ Architecture · Development; (3) intent in italics: Lock the file/structure contract. See `## PIPELINE` in `CLAUDE.md`.

**Preconditions** - `docs/specs/01-scoping.md`, `02-featuring.md` and `03-surfaces.md` must exist. If one is missing: stop, name the missing file and the phase that writes it, and point to `/python-show-state`. Never rebuild a missing spec from memory. If `docs/specs/04-architect.md` already exists, ask with `AskUserQuestion` before going further: `Keep the existing contract (recommended)` / `Rebuild it`.

At start: read `@rules/mvc.md` (tree, batches, MVC conventions) and `@rules/qss.md` (tokens → QSS). **If the Salesforce CLI integration is on (Phase 1), also read @rules/sf-cli.md** (runner, exceptions, Org Manager scaffold). Read `docs/specs/01-scoping.md` through `03-surfaces.md` for the validated decisions (the derived palette is in `01-scoping.md`). From the binding references, read only what the contract needs: `design-system.md` §2 to §4 and §13 (token names), `layout.md` §1 and §12 (global structure, composition patterns). Open another section only when a row of the contract depends on it.

Present (in the user's language, as plain Markdown — never inside a code block):

1. **Complete project tree** (model: `@rules/mvc.md`) as a `| Path | Role |` table: one row per file, path relative to the project root, conditional files only when their option is on. The design-system files are always part of it: `views/base.py`, `views/overlays.py`, `utils/styles.py`, `utils/a11y.py`, `utils/icons.py` (plus `views/sliding_underline.py` when the retained composition has tabs / horizontal navigation).

   **If the Salesforce CLI integration is on (Phase 1)**: add the runner + Org Manager files to the tree (`models/sf_cli.py`, `views/org_manager_view.py`, `controllers/org_manager_controller.py`). The `sf` runtime prerequisite and the `SF_CLI_PATH` setting are part of the contract. See @rules/sf-cli.md.

2. **Tokens → planned QSS rules table** (`styles_light.qss` + `styles_dark.qss` selectors and the tokens they consume):

| design-system.md token | Light value | Dark value | Target QSS rule                                                                        |
| ---------------------- | ----------- | ---------- | -------------------------------------------------------------------------------------- |
| `bg`                   | `<light>`   | `<dark>`   | QMainWindow, #main_content                                                             |
| `bg-subtle`            | `<light>`   | `<dark>`   | #topbar (chrome, surface ladder N1)                                                    |
| `primary-600`          | `<light>`   | `<dark>`   | QPushButton[variant="primary"]; QTabBar::tab:selected color + SlidingUnderline (light) |
| …                      | …           | …          | …                                                                                      |

`<light>` / `<dark>` are placeholders, not values: fill them from the derived palette recorded in `01-scoping.md`.

The example rows use the **default composition** (topbar + tabs). The `objectName` anchors and QSS targets always follow **the retained composition from `docs/specs/03-surfaces.md`** — another pattern (`layout.md` §12) replaces them with its own widgets and anchors (`#sidebar`, `#menu_bar`, `#master_list`/`#detail_pane`).

**If the splash screen is on (Phase 3)**: add `views/splash_screen.py` to the tree, note the `SPLASH_MIN_DURATION_MS` + `SPLASH_COLORS` constants in `config.py`, and the `main.py` orchestration (`create_splash` before `MainWindow`, `splash.finish(window)` after the min duration). The icon source (Phase 1 icon reused, path provided in Phase 3, or text-only) is part of the contract. See @rules/splash.md.

3. **Source → test mapping** (only if tests enabled in Phase 1): each source module → its `test_*.py` file (incl. `models/sf_cli.py` / `controllers/org_manager_controller.py` if the Salesforce integration is on). See `@rules/tests.md`.

**→ Validation required.** Ask with `AskUserQuestion`: `Validate the contract (recommended)` / `Adjust`. On `Adjust`, take the change as free text, apply it, show only the changed parts, and ask again. Repeat until validated. Once validated, the contract is locked.

Any deviation (merge, split, rename, addition, removal of a file or library) requires:

1. Stop.
2. Declare the deviation + justification.
3. Validation before resuming.

**Blocking rule**: do not deliver Batch 1 until validation is explicit.

## Write the spec

Once validated, write the full contract to `docs/specs/04-architect.md` (in the user's language), with these sections in this order. Headings are `## N. <title>`: translate the title, keep the number, because the numbers are the language-independent anchors read by `.claude/scripts/check-contract.mjs`.

1. File tree - the `| Path | Role |` table, each path in backticks.
2. Tokens → QSS rules - the tokens table, with the project values.
3. Source → test mapping - `| Source | Test |` table; if tests are off, the single line `None (tests disabled in Phase 1).`
4. Locked options - DB, Salesforce CLI, splash screen, tests, packaging, i18n: on or off, as validated in Phases 1 and 3.

This file is the **locked source of truth** re-read by `/python-p5-development`, `/python-load-project`, `/python-show-contract`, `/python-add-feature`, and `/python-refactor-code`.

→ Chain to `/python-p5-development` after validation.
