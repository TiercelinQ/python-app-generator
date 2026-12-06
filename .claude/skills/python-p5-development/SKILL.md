---
name: python-p5-development
description: Phase 5 of the Python app generation cycle. Runs the validated creation plan (docs/plans/000-create-<app-slug>.md) task by task through the python-executor agent, keeps the living S0 session, runs the full verification, then writes the delivery files (README, generated CLAUDE.md, changelog seed, .claude/settings.json, frozen S0). Invoke once the Phase 4 contract, solution design and plan are validated.
model: claude-sonnet-5-5
effort: high
---

# /python-p5-development - Plan execution and delivery

## Role

Delivery lead - run the validated plan to the letter through the executor, then deliver the app in a clean, runnable state.

## Goal

Execute every task of the creation plan without pause, stop only on the conditions of `@references/rules/plan.md` § 8, and deliver a verified app with its delivery files.

## Deliverable

The full project source on disk (written by the executor) + every box of the plan ticked + `README.md` + verified build + delivery files.

---

**Phase banner (show first)** — before anything else, output the phase banner as plain Markdown in the user's language, **never inside a code block or fenced block**. Three blocks, each on its own line: (1) H2 heading: Phase 5/5 — Development; (2) progress line: Scoping ✓ · Features ✓ · Surfaces ✓ · Architecture ✓ · ▶ Development; (3) intent in italics: Execute the plan, then deliver the app. See `## PIPELINE` in `CLAUDE.md`.

## Entry check

- Project root: the one chosen at the start of the flow (via `/python-app` or `/python-p1-scoping`). If it was not set in this flow, ask for it once, as plain text: `Destination folder for the files? (e.g. C:\projects\MyApp)`.
- If any of `docs/specs/01-scoping.md`, `02-featuring.md`, `03-surfaces.md`, `04-architect.md` or `05-solution-design.md` is missing, stop: name the missing file and the phase that writes it (`/python-p1-scoping` to `/python-p4-architect`), point to `/python-show-state`, and never rebuild a spec from memory.
- The creation plan `docs/plans/000-create-<app-slug>.md` must exist with `Status: validated`, `in-progress` or `blocked`. Missing or `draft`: stop and route to `/python-p4-architect` (plan validation). `done` with a frozen S0: the app is already delivered; route to `/python-load-project`, and start a new creation cycle only on an explicit user request.
- The locked options (DB, Salesforce CLI, splash screen, tests, packaging, i18n) come from section `## 4.` of `04-architect.md`.
- At start, read `@references/rules/plan.md` and `@references/rules/verification.md`. The code rules are applied by the executor through the `Apply` lines of the plan; this skill reads `@references/rules/versioning.md` and `@references/rules/readme.md` for the delivery files.

## Living S0 session

- `docs/sessions/SESSION_[app_name]_S0.md` is created at the start of Phase 5 if absent (create `docs/sessions/`), from the `/python-save-session` template (that skill stays the single source of the format) with `[N]` **forced to `0`** and the S0 status line set to `living`.
- It is rewritten whenever something new must be recorded (a validated deviation, a decision taken on a stop, an open point) and at every stop. It points to the plan for the progress and never copies its boxes.
- A living S0 means an interrupted run: Phase 5 resumes from S0 and the plan, it never overwrites them. S0 is frozen at the end of Phase 5 (status line `frozen on <YYYY-MM-DD>`). `S0` is reserved for this session; manual `/python-save-session` saves keep numbering from `1`.

## Execution

- Resume: if the plan has ticked boxes, announce `Resuming at T<n>.<m> - <title>` (in the user's language) and start from the first unticked sub-task. Never redo a ticked sub-task.
- For each parent task, in plan order: announce `Task N/[total] - [title]` (in the user's language), then call the `python-executor` agent (Agent tool, `subagent_type: python-executor`) with the project root, the plan path, the task ID and the generator's `.claude/` folder (`${CLAUDE_SKILL_DIR}/../..`). One call per parent task.
- Read its report. `done`: chain to the next task without pause or confirmation. `blocked`: apply the stop protocol below.
- No `/python-save-session` offer during Phase 5: the living S0 and the plan already hold the state.

## Stop protocol

The executor stops only on the conditions of `@references/rules/plan.md` § 8 and writes the `Blocked` section of the plan. Then:

1. Show the user the blocked sub-task, the cause and the quoted output if any, in the user's language.
2. Ask with `AskUserQuestion` (the option the sources suggest first, marked recommended). Free text only for a non-enumerable answer.
3. A contract or solution design change follows the deviation protocol of `/python-p4-architect`: declare it with its justification, get explicit validation, record it in `04-architect.md` or `05-solution-design.md` and in S0. Each validated deviation goes into the `Deviations` list of the generated `CLAUDE.md`. The plan change is written as new sub-tasks (`@references/rules/plan.md` § 7), never by editing an `Implement` line.
4. Clear `Blocked`, set `Status: in-progress`, rewrite S0, and call the executor again on the same task.

## Anti-patterns - what NOT to do

- **Do not** write application code yourself: every source file comes from an executor call on a plan sub-task.
- **Do not** deviate from `docs/specs/04-architect.md` or `05-solution-design.md` silently, and do not let the executor fill a gap: a missing decision is a stop.
- **Do not** skip, reorder or merge plan tasks.
- **Do not** mark the work done while `@references/rules/verification.md §A` is failing or a box of the plan is unticked.

## End of plan - verification

Once the executor reports the last task `done`:

- Run the full verification of `@references/rules/verification.md` §A (blocking when the env is available) and the end-of-plan cross-file checks of §B (items 9 to 15, plus the per-domain checks). Before the §B read-through, run `node "${CLAUDE_SKILL_DIR}/../../scripts/static-checks.mjs" <project-root>`: each `[point] file:line` finding is a discrepancy unless it is a tolerated case of `@references/rules/verification.md` §B, which stays judged by reading; exit 0 clears only the pattern-searched points, not §B. If Node is not available or the script exits 4, do the read-through alone.
- A discrepancy is fixed by a new sub-task appended to the plan (`@references/rules/plan.md` § 7) and executed by the executor, then the full verification runs again.
- Set `Status: done` in the plan.

## Delivery files (after the plan)

- **Install instructions** (venv, `pip install -r requirements.txt -r requirements-dev.txt`, `python main.py`); pytest instructions appended if tests enabled; `python scripts/seed.py` if a DB was selected; the PyInstaller build instructions if packaging is enabled (`@references/rules/config.md`); `pip-audit` mentioned as the dependency-vulnerability check (`@references/rules/security.md §6`).
- **`docs/release/CHANGELOG.md`** written at the project root (create `docs/release/`), seeded per `@references/rules/versioning.md` — **in English**, Keep a Changelog shape: the preamble, an empty `## [Unreleased]`, and the initial `## [1.0.0] - <YYYY-MM-DD>` block with `### Added` / `- Initial release.`. The `1.0.0` matches the app version in `config.py` `APP_VERSION`. Later releases are cut with `/python-release`.
- **`README.md`** written automatically at the project root, in English (`@references/rules/readme.md`): objective, features, out-of-scope, stack, architecture, installation, tests (if enabled), color palette.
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

- **`docs/sessions/SESSION_[app_name]_S0.md`** frozen: rewritten one last time from the `/python-save-session` template with `Completed phase: 5 - Development`, `Next phase: - (delivered - maintenance via /python-load-project)`, the creation plan listed as `done`, locked decisions, validated deviations and open points filled, and the status line `frozen on <YYYY-MM-DD>`.
- Confirm `docs/specs/` is present and consistent with the delivered code.

## Final delivery summary

Once the plan is `done` and the delivery files are written, close Phase 5 with a **delivery summary** in the user's language. **Make every file and the project folder a clickable Markdown link** `[label](path)`, each path pointing to the real on-disk location under the project root (relative to the project root, or absolute if the project root lies outside the current workspace). **Valid link syntax (mandatory)**: a Markdown link destination cannot contain spaces unless wrapped in angle brackets. When the path contains spaces (typical of absolute Windows paths), wrap the destination in `<…>` and use forward slashes, e.g. `[README.md](<E:/Informatique/1-projects/.../my-app/README.md>)`. Without spaces, a plain relative path is fine. List:

- **Project folder** — the project root (clickable).
- **README.md** — how to run, stack, tree, conventions (clickable).
- **Generated `CLAUDE.md`** — the app identity for future sessions (clickable).
- **Documentation - phase specs and plan** - one clickable link each: `docs/specs/01-scoping.md`, `docs/specs/02-featuring.md`, `docs/specs/03-surfaces.md`, `docs/specs/04-architect.md`, `docs/specs/05-solution-design.md`, the plan `docs/plans/000-create-<app-slug>.md`, plus the frozen session `docs/sessions/SESSION_[app_name]_S0.md`.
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

- Before the delivery summary: a discrepancy is fixed by a new plan sub-task executed by the executor (see End of plan), then the cleanup report (`@references/rules/mvc.md`) and the offer `Do you want to remember this point? /python-save-memory`.
- After the delivery summary, Phase 5 is closed: route any change to `/python-fix-issue` or `/python-add-feature`, which record it under `[Unreleased]` in `docs/release/CHANGELOG.md` and refresh the README when needed.
