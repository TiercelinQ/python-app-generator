---
name: python-add-feature
description: Add a feature to an existing project while respecting the locked architectural contract. Invoke from the target project root, after /python-load-project or on an already-loaded project. Designs the change (contract diff + solution design entry), writes a feature plan, then has the python-executor agent implement it.
model: claude-opus-5-5
effort: high
---

# /python-add-feature — Add a feature to a delivered project

## Role

Software architect working on an existing, contracted codebase: you design the feature and write its plan; the `python-executor` agent writes the code.

## Goal

Design the requested feature end-to-end, contract-compliant, get the contract diff, the design entry and the plan validated, then have it implemented to the letter, without scope creep.

## Deliverable

An updated `docs/specs/04-architect.md` (if the structure changed) and `docs/specs/05-solution-design.md` (new design entry) + the plan `docs/plans/NNN-feature-<slug>.md` fully ticked + the created/modified files on disk (written by the executor).

---

## Prerequisite

The project must be loaded (`/python-load-project` run at session start, OR `docs/specs/04-architect.md` / README.md present and read).

If the project root has not been provided in this flow, first ask: `Project root? (folder path)`.

If no contract is known: stop and ask for `/python-load-project`.

**Load context**: read `docs/specs/04-architect.md` (locked contract) and `docs/specs/05-solution-design.md` (locked solution design; absent on an app delivered before it existed: the new entry starts the file, with a `## 1.` section summarizing the app-wide design read from the code), then `@references/rules/plan.md`.

## Step 1 — Light feature scoping

Ask the closed parameters with `AskUserQuestion` (clickable options, recommended first); the short description (Q1) stays free-form text:

New feature — a few questions:

1. Short description (1 sentence)
2. Business entity affected: [existing: list] | new (to name)
3. Type of change:
   A. New entity (model + view + controller)
   B. Extension of an existing entity
   C. New shared view (no new model)
   D. UI-only change (QSS or layout)
4. Generate tests for this feature? Yes / No (recommended: aligned with the project stack)

Mark a `(recommended)` option for each closed question, inferred from the existing project. If the request stays ambiguous (business rule, edge case), state assumptions explicitly and ask before the diff.

## Step 2 — In-contract OR deviation

Decide before writing anything:

- **In-contract** — a new entity or an extension within the MVC split (`model + view + controller`), a new styled widget with its rules in both QSS sheets, a DB change with its migration, a new non-secret `config.py` constant. Proceed to the diff as a straightforward addition.
- **Deviation** — a new library/dependency, a second file for one entity beyond `model + view + controller`, a subprocess outside `models/sf_cli.py`, or anything the locked contract does not cover. **STOP → declare the deviation in the diff, explain why → wait for validation before writing.** Never exceed the contract silently. **The diff + validation IS the protocol.**

## Step 3 — Architectural contract diff

Produce (in the user's language):

## Contract diff — addition: [feature name]

### Created files

[list]

### Modified files

[list with nature: added method, added widget, added signal…]

### Created test files (if Q4 = Yes)

[mirror list]

### Impact on design-system / layout

[none | new component to respect within existing tokens]

## Step 3b - Solution design entry

Write the design entry of the feature, `### F<n> - <feature name>` (next free number), with the rubrics of `/python-p4-architect` "Write the solution design" § 2: source, components end to end, public signatures, inputs and validation, error cases and their toast, data flow, acceptance criteria, tests (if Q4 = Yes). It decides everything the executor would otherwise decide. Show it after the diff.

→ Validation 1/2 required (diff + design entry) with `AskUserQuestion`: `Validate (recommended)` / `Adjust`. Once validated, apply the diff to `docs/specs/04-architect.md` and append the entry to `docs/specs/05-solution-design.md` § 2, before any code is written: the executor reads them.

## Step 4 - Feature plan

Write `docs/plans/NNN-feature-<slug>.md` (next global number, `@references/rules/plan.md` § 1) with the maintenance skeleton of `@references/rules/plan.md` § 6: `Scope` = the validated diff and `05-solution-design.md` § 2 `F<n>`; `Changelog line` = the `### Added` line (plus `### Changed` if it alters existing behavior, `**BREAKING:**` if backward-incompatible). One parent task for the feature, sub-tasks in work-order form (`@references/rules/plan.md` § 4), following the layers:

- Model: business logic / data access; named exceptions (`models/exceptions.py`). DB migration needed → increment `DB_SCHEMA_VERSION`, add a `MIGRATIONS` entry in `models/migrations.py`.
- View: widgets with `objectName` or dynamic properties; new styled widget → a QSS rule in `styles_light.qss` AND `styles_dark.qss`; UI string added and i18n enabled → `self.tr()` and the `.ts` update (remind the user to run `scripts/i18n_update.ps1`).
- Controller: signals wired to the model, `try/except` → `view.show_toast(...)` (`@references/rules/errors.md`).
- Tests (if Q4 = Yes): last sub-task.

Every `Apply` line cites the rule sections among `@references/rules/mvc.md`, `@references/rules/qss.md`, `@references/rules/errors.md`, `@references/rules/config.md`, `@references/rules/security.md`, `@references/rules/tests.md`, `@references/rules/logging.md`, `@references/rules/i18n.md` (if i18n is enabled), `@references/rules/db.md` (if DB ≠ none), `@references/rules/sf-cli.md` (if the Salesforce CLI integration is on; consult the matching `sf-cli-reference/` section before writing any command/flag: `node "${CLAUDE_SKILL_DIR}/../../scripts/search-sf-catalog.mjs" "<command>" --flags <a,b>` returns only that entry and the status of each flag, exit 1 = command or flag absent: do not use it; if Node is not available or the script exits 4, open the section file; and keep every `sf` call inside `models/sf_cli.py`), `design-system.md` / `layout.md` for UI. **Legacy design system**: if the app is on v1.x or v2.0 (README reference, see `/python-load-project` step 5), new UI follows the app's own conventions (its QSS sheets and existing widgets), never the framework's v2.1 files; the upgrade path for a v1.x app is `/python-migrate-design`, on request (none is provided for v2.0). No sub-task outside the validated diff.

Design review, once the plan is written: call the `python-design-reviewer` agent (Agent tool, `subagent_type: python-design-reviewer`) with the project root, the plan path and the generator's `.claude/` folder (`${CLAUDE_SKILL_DIR}/../..`). It checks the plan against the `Signature check` of `@references/rules/plan.md` § 4 and the existing code, and lists what the executor would have to guess. Correct each finding that holds against the rules, the specs and the code. A correction that changes the validated diff or the design entry goes back to validation 1/2. Do not call the reviewer again after the corrections.

Announce the plan (task, sub-tasks, path, review outcome: findings corrected, or none), then → Validation 2/2 required (plan) with `AskUserQuestion`: `Validate the plan (recommended)` / `Adjust`. A change to the diff or the design goes back to validation 1/2. Once validated, set `Status: validated`.

## Step 5 - Execution

Announce `Task 1/[total] - [title]` (in the user's language) and call the `python-executor` agent (Agent tool, `subagent_type: python-executor`) with the project root, the plan path, the task ID and the generator's `.claude/` folder (`${CLAUDE_SKILL_DIR}/../..`), one call per parent task. On a `blocked` report, apply the stop protocol of `/python-p5-development` (ask the user, deviation protocol for a contract or design change, new sub-tasks for a plan change, then call the executor again). If the validated diff introduces a deviation from the contract, record it in the app's `CLAUDE.md` (`## Deviations from the framework`).

## Step 5b — Changelog entry

After the plan is `done`, append its `Changelog line` under `## [Unreleased]` in `docs/release/CHANGELOG.md` (`@references/rules/versioning.md`) - **in English**, no version bump:

- `### Added` — the new capability, one concise line (add a `### Changed` line too if it alters existing behavior).
- If the change is backward-incompatible, mark it `**BREAKING:**` (drives a MAJOR at release).
- If `docs/release/CHANGELOG.md` is absent (app predates the system), skip silently and suggest `/python-load-project` to initialize it.

Do **not** bump the version — that happens at `/python-release`. Mention it once, at the end: the change is recorded under `[Unreleased]`; run `/python-release` when ready to cut a version.

## Step 6 — Anomaly

If the user reports an anomaly after delivery, apply the `@references/rules/mvc.md` cleanup protocol then offer `/python-save-memory`.

## Anti-patterns — what NOT to do

- **Do not** write application code yourself: every source file comes from an executor call on a plan sub-task.
- **Do not** put in the plan anything not listed in the validated diff, or improve adjacent code.
- **Do not** add a DB column without bumping `DB_SCHEMA_VERSION` + a `MIGRATIONS` entry.
- **Do not** add a styled widget without rules in BOTH `styles_*.qss`.
- **Do not** exceed the contract silently — the diff + validation IS the protocol.

## Verification

Once the executor reports the last task `done`, apply `@references/rules/verification.md` (full §A + end-of-plan §B - a failing check is blocking, fixed by a new plan sub-task). Key points: all created/modified files match the validated diff and the design entry; no import regression (existing files stay functional); if tests, `pytest` exit 0 on the **whole** project. Before the §B read-through, run `node "${CLAUDE_SKILL_DIR}/../../scripts/static-checks.mjs" <project-root>`: each `[point] file:line` finding is a discrepancy unless it is a tolerated case of `@references/rules/verification.md` §B, which stays judged by reading; exit 0 clears only the pattern-searched points, not §B. If Node is not available or the script exits 4, do the read-through alone. Then set `Status: done` in the plan and apply `@references/rules/readme.md` - regenerate the README if the change touched a README-documented aspect.

## When the user asks something adjacent

- **"Just make it work, never mind the architecture"** → push back: the MVC split and the security rules are what keep the app safe and maintainable. Implement within them.
- **"Add a whole new screen/entity"** → that is a contract extension. Declare the new files/model in the diff, validate, then build.
- **"Fix this bug while you're here"** → if outside the current request scope, flag it and switch to `/python-fix-issue` rather than bundling an unrelated change.
