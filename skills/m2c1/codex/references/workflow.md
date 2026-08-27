# Native Codex M2C1 workflow

This reference adapts the original M2C1 protocol, numbered Phase 0 through Phase 12, to Codex. The main agent owns gates and integration. Subagents provide bounded outputs and evidence.

## Phase 0 — Setup and recovery

1. Determine Execute, Orchestrate-only, or Resume mode from the request and existing state.
2. Read applicable project instructions and inspect the repository before writing.
3. Create or reuse `.codex/m2c1-<slug>/` with:

   - `research/`
   - `tasks/`
   - `reports/`
   - `PROGRESS.md`

   Create subdirectories lazily when their first file is written, or accept that empty directories will not persist in Git. Do not add meaningless placeholder files solely to retain them.
4. Inventory available native tools: shell, patch editing, web or docs search, browser control, connectors, and subagents. Browser automation is required only when the product or verification needs browser interaction; Playwright is not a universal prerequisite.
5. Note existing uncommitted changes and ownership boundaries in `PROGRESS.md`.

Gate: the run has a unique state directory, repository instructions are known, and prior user work is protected.

## Phase 1 — Brain dump to PRD

1. Read the PRD template in `planning-artifacts.md`.
2. Synthesize the user's brief and repository evidence into `PRD.md`, under 500 lines.
3. Preserve stated intent and exclusions. Put unresolved material choices under Open Decisions; do not invent features.
4. If the user requested autonomous execution and the open items are reasonably inferable, record assumptions and proceed. Ask only material questions.

Gate: `PRD.md` defines vision, users, core flows, constraints, acceptance signals, and unresolved decisions.

## Phase 2 — First research wave

1. Identify genuinely distinct domains whose answers could change architecture or implementation.
2. Delegate independent domains in parallel when this saves time or protects main-thread context. Use at most the available subagent slots.
3. Research current facts from primary sources when facts can change. Inspect the local codebase before recommending replacement technology.
4. Store one file per domain in `research/<domain>.md` using the research template.
5. Do not delegate a research wave when the repository and official docs already settle the question; mark the phase `not-needed` with evidence.

Gate: each material domain has a recommendation, alternatives, risks, sources, and implications for discovery.

## Phase 3 — Discovery and decision audit

1. Read the PRD, research, project docs, nearby code, assets, and existing conventions.
2. Create `DISCOVERY.md` using the template and number decisions `D1`, `D2`, and so on.
3. Resolve or explicitly defer:

   - scope and exclusions;
   - user roles and primary workflows;
   - data entities and contracts;
   - external services, authentication, and failure modes;
   - security and secret handling;
   - interface and accessibility expectations;
   - performance, cost, and concurrency bounds;
   - testing, deployment, monitoring, and acceptance criteria.

4. Ask whether an implementation agent could act without guessing about a material behavior. If not, use repository evidence, make a reversible assumption, or ask the user.

Gate: `DISCOVERY.md` is marked Complete, or contains a clearly bounded assumptions/deferred-decisions section that does not block the next safe work.

## Phase 4 — Implementation research wave

Run this phase only when discovery introduced decisions that require additional current or technical evidence.

1. Research exact implementation patterns, APIs, versions, migrations, test fixtures, deployment constraints, and tool requirements.
2. Assign disjoint domains to subagents and require primary-source links for unstable technical claims.
3. Store results as `research/<domain>-implementation.md`.

Gate: architectural and tooling choices are evidence-backed and compatible with `DISCOVERY.md`.

## Phase 5 — Tool and environment setup

1. Build a tool inventory: existing runtime, project dependencies, CLIs, browser tools, MCP/connectors, APIs, databases, services, environment variables, and deployment targets.
2. Classify each item:

   - already available;
   - safe project-local setup;
   - external mutation needing explicit authorization;
   - human-only step;
   - optional/deferred.

3. Prefer repository-local dependencies and existing tools. Do not install global tools merely for convenience.
4. Configure only what the next implementation phase actually needs.
5. Keep secret names, not values, in documentation. Ensure secret-bearing files are ignored by version control before writing them.

Gate: all tools required for the next implementation phase are configured, or a precise human handoff is recorded while unblocked work continues.

## Phase 6 — Tool verification

Verify every required configured tool with a real, non-destructive operation:

- CLI: version/help plus a project-relevant smoke operation;
- config: parse and validate required keys;
- API or MCP: a safe read operation returning valid data;
- database: isolated create/read/update/delete only in an authorized disposable environment;
- browser session: open the relevant page and confirm the expected state;
- filesystem: required paths and permissions;
- build runtime: install, build, and minimal execution.

Write `reports/tool-verification.md` with tool, status, operation, evidence, and notes. Required failures block dependent tasks; optional failures do not.

Gate: every tool required for the next phase passes or has a documented, dependency-aware blocker.

## Phase 7 — Project knowledge packaging

The original M2C1 created a skill for every tool and domain. In Codex, create project skills only when reusable, non-obvious guidance will materially reduce errors.

1. Inventory candidates: complex external API usage, unusual architecture, fragile operational workflow, distinctive testing method, or project-specific domain rules.
2. Reuse installed skills when they already cover the need.
3. For justified new skills, use the `skill-creator` workflow and place repo-scoped skills under `.agents/skills/<name>/`.
4. Keep ordinary library usage, copied documentation, obvious commands, and one-off decisions in project docs or task files instead of new skills.
5. Validate every created skill and reference it from the tasks that need it.

Gate: execution agents can discover all non-obvious reusable guidance without a proliferation of redundant skills.

## Phase 8 — Context and state checkpoint

Codex can compact context automatically; do not ask the user to run a compaction command.

1. Re-read `PRD.md`, `DISCOVERY.md`, tool verification, research summaries, and `PROGRESS.md`.
2. Reconcile contradictions using the authority order in `SKILL.md`.
3. Update `PROGRESS.md` with completed phases, assumptions, blockers, and the next gate.
4. Keep large raw logs outside core authority files; link to them from reports.

Gate: a fresh Codex run could resume from files without relying on chat history.

## Phase 9 — PHASES.md creation

1. Read the execution artifact templates.
2. Create `PHASES.md` from discovery, research, verified tools, and repository structure.
3. Define dependency-ordered implementation phases. Every task needs objective, exact scope, ownership, inputs, outputs/contracts, dependencies, acceptance criteria, and verification.
4. End each implementation phase with a regression task.
5. Make the last phase comprehensive acceptance and end-to-end verification. Use the closest authorized environment; do not assume deployment permission.

Gate: every requirement maps to one or more tasks, every task maps to verification, and exclusions are explicit.

## Phase 10 — Task sharding

1. Create `tasks/phase-N/task-N-M.md` for each task using the task template.
2. Delegate drafting by phase only when agents can write disjoint task files.
3. Each task file must be a sufficient prompt for a fresh execution subagent, while pointing to authoritative context instead of duplicating it excessively.
4. Include file ownership. Tasks that touch the same files must be ordered, not run concurrently.

Gate: task files are complete, bounded, dependency-correct, and executable with available permissions and tools.

## Phase 11 — Synergy and risk review

Use parallel read-only reviewers when the plan is large enough. Cover at least:

- cross-task contracts and schemas;
- dependency order and shared-file conflicts;
- missing requirements or unowned work;
- test gaps and false-positive acceptance criteria;
- security, privacy, data loss, and external-action risks;
- deployment and rollback assumptions.

Store findings in `reports/synergy-review.md`. The main agent adjudicates findings and patches the plan/task files. Escalate to the user only for material product choices or new authorization.

Gate: no unresolved high-impact contradiction, ownership collision, or untested critical path remains.

## Phase 12 — Runtime artifacts and execution handoff

1. Finalize `PROGRESS.md` with all planned tasks initially `pending` unless already done.
2. Create `RUNBOOK.md` from the execution template. It replaces the Claude-specific `START.md` and `/start` convention.
3. Add a concise M2C1 section to the nearest applicable project `AGENTS.md`. If the project has no applicable `AGENTS.md`, create one at the project root. Preserve existing instructions and keep within the instruction-size budget; link to artifacts rather than copying them.
4. In Orchestrate-only mode, report that the plan is ready and stop.
5. In Execute mode, immediately continue into the execution loop.

Gate: a fresh Codex run can identify the next eligible task and its required context.

## Native execution loop

Repeat until no eligible tasks remain:

1. Read `PROGRESS.md`; select the lowest-order `pending` task whose dependencies are `done`.
2. Mark it `in-progress` before implementation.
3. Decide ownership:

   - main agent for integration-heavy, security-sensitive, ambiguous, or shared-file work;
   - one worker subagent for bounded implementation with explicit file ownership;
   - parallel subagents only for independent tests, analysis, or disjoint files.

4. Execute the task protocol: orient, inspect, plan, edit, test, review diff, update artifacts.
5. Mark `done` only when acceptance criteria and specified checks pass. Store concise evidence in `PROGRESS.md` or a report.
6. If blocked, record the exact dependency, error, attempted fixes, and safe next action. Continue other eligible tasks.
7. After all implementation tasks in a phase, run its regression task before advancing.
8. Run final acceptance verification across all in-scope user flows and integrations.

Do not create commits, branches, pushes, PRs, merges, deployments, or external messages unless authorized. If authorized, record identifiers and observable results.

## Failure handling

1. **Worker recovery:** diagnose and try a materially different safe fix; never repeat an identical failing action in a loop.
2. **Orchestrator intervention:** inspect evidence, steer the worker, or assign a narrow diagnostic/fix task.
3. **User handoff:** when a human-only step or new authorization is required, state the exact action, why it is needed, and what remains unblocked.

Preserve the workspace and orchestration artifacts on failure. Do not hide incomplete verification behind a generic success summary.
