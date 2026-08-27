# Execution artifact templates

Read the relevant section immediately before creating that artifact. Keep paths relative to `.codex/m2c1-<slug>/` unless a project instruction requires otherwise.

## PHASES.md

```markdown
# <Project> — Implementation Phases

Authority: DISCOVERY.md, subject to latest user and AGENTS.md instructions
Mode: Execute | Orchestrate only
Target branch/worktree: <current or authorized target>

## Scope exclusions
- <Do not implement>

## Architecture and stack
| Layer | Choice | Evidence/decision |
|---|---|---|
| <Layer> | <Technology> | <D# or research> |

## Tools and project skills
| Tool/skill | Purpose | Verified? |
|---|---|---|
| <Name> | | yes/no/not-needed |

## Testing methods
| Method | Command/tool | Evidence expected |
|---|---|---|
| Unit | | |
| Integration | | |
| Build/type/lint | | |
| User flow | | |

## Phase overview
| Phase | Goal | Tasks | Depends on |
|---|---|---:|---|
| 1 | <Goal> | <N> | — |
| N | Final acceptance | <N> | All |

## Phase 1 — <Name>
### Task 1.1 — <Title>
- Objective: <Outcome>
- Ownership/files: <Exact paths or component>
- Depends on: <Task IDs or none>
- Provides/contracts: <Interfaces, schemas, outputs>
- Acceptance:
  - [ ] <Observable criterion>
- Verification:
  - [ ] <Command or user flow>

### Task 1.R — Phase regression
- [ ] Verify all Phase 1 acceptance criteria together
- [ ] Run relevant prior regression checks

## Final phase — Acceptance and end-to-end verification
- <Tasks covering every critical path, integration, error path, and performance bound>

## Dependency graph
`1.1 -> 1.2 -> 1.R -> 2.1`

## Requirement traceability
| Requirement/decision | Task(s) | Verification |
|---|---|---|
| <PRD item or D#> | <IDs> | <Check> |
```

## Task file

```markdown
# Task N.M — <Title>

Status: pending
Owner: main | subagent:<name>

## Objective
<Bounded outcome>

## Authority and context
- DISCOVERY decisions: <D#>
- Phase: <link/section>
- Relevant research/skills: <paths>

## Dependencies and inputs
- <Task or artifact>

## Ownership
Files/components this task may modify:
- `<path>` — <purpose>

Files/components it must not modify:
- `<path or boundary>`

## Implementation notes
1. <Necessary non-obvious guidance>

## Contracts
### Provides
- <API/schema/type/output>
### Consumes
- <Upstream contract>

## Acceptance criteria
- [ ] <Measurable criterion>
- [ ] No unrelated changes

## Verification
- [ ] `<command>` — <expected result>
- [ ] <User-flow or integration check>
- [ ] Review diff for scope and regressions

## Completion evidence
<Filled by executor: files changed, checks and results, remaining risk>
```

Task rules:

- A task must fit one agent and have explicit file ownership.
- Shared-file tasks run sequentially.
- Do not require commits, pushes, deploys, or external mutations unless authorized.
- Acceptance criteria describe behavior, not merely file existence.

## PROGRESS.md

```markdown
# <Project> — M2C1 Progress

Updated: <timestamp>
Mode: Execute | Orchestrate only | Resume
Current gate: Phase <N> — <name>
Next action: <specific action>

## Run context
- Orchestration root: `.codex/m2c1-<slug>/`
- Target: <branch/worktree/environment>
- Existing user changes: <paths/summary>
- Authorization boundaries: <what is and is not authorized>

## M2C1 setup phases
| Phase | Status | Evidence/notes |
|---:|---|---|
| 0 | done | |
| 1 | done | `PRD.md` |
| 2 | done/not-needed | |
| ... | | |
| 12 | pending | |

## Implementation phases
| Phase | Status | Done/total | Regression |
|---|---|---:|---|
| 1 | pending | 0/N | pending |

## Tasks
| Task | Title | Status | Owner | Evidence/notes |
|---|---|---|---|---|
| 1.1 | <Title> | pending | | |

## Tool verification
| Tool | Status | Evidence |
|---|---|---|
| <Tool> | pass/fail/not-needed | |

## Blockers and human handoffs
| Item | Blocks | Owner | Exact next step |
|---|---|---|---|
| <None> | | | |

## Assumptions and deferred work
- <Item and validation point>
```

Status values: `pending`, `in-progress`, `done`, `blocked`, `failed`, `not-needed`, `deferred`.

## RUNBOOK.md

```markdown
# <Project> — Codex M2C1 Runbook

## Resume sequence
1. Read applicable `AGENTS.md` files.
2. Read `.codex/m2c1-<slug>/PROGRESS.md`.
3. Read `DISCOVERY.md`, then `PHASES.md`.
4. Select the first pending task whose dependencies are done.
5. Read its full task file and referenced skills/research.

## Execution protocol
1. Mark task `in-progress`.
2. Inspect owned files and current tests.
3. Implement only the task scope.
4. Run specified verification and review the diff.
5. Record observable evidence and mark `done`, or record a precise blocker.
6. Run the phase regression before advancing.

## Delegation rules
- Use native Codex subagents for bounded independent work.
- Prefer parallel read-only work; parallel writes require disjoint ownership.
- Wait for required results and integrate them in the main agent.

## Authorization boundaries
- <Project-specific limits for git, deploys, external services, credentials>

## Recovery
- Do not repeat identical failing actions.
- Preserve user changes and orchestration state.
- Continue unblocked tasks; report exact human handoffs.

## Completion
- All in-scope tasks and regressions done
- Final acceptance checks recorded
- PROGRESS.md matches repository reality
```

## Project AGENTS.md section

Append or merge a concise section; do not overwrite unrelated instructions.

```markdown
## M2C1 orchestration

- State: `.codex/m2c1-<slug>/PROGRESS.md`
- Product authority: `.codex/m2c1-<slug>/DISCOVERY.md`
- Plan: `.codex/m2c1-<slug>/PHASES.md`
- Task specs: `.codex/m2c1-<slug>/tasks/`
- Runbook: `.codex/m2c1-<slug>/RUNBOOK.md`
- Resume by reading PROGRESS, DISCOVERY, PHASES, then the next eligible task.
- Use native Codex subagents only for bounded work with explicit ownership.
- Preserve existing changes and obey authorization boundaries in PROGRESS.md.
```

Keep this section as links and invariants. Do not duplicate the full plan or discovery document into `AGENTS.md`.
