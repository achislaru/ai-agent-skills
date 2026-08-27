# Planning artifact templates

Read the relevant section immediately before creating that artifact. Adapt headings to the project, but preserve authority, decisions, sources, and evidence.

## PRD.md

```markdown
# <Project> — Product Requirements Document

Created: <date>
Status: Draft | Confirmed
Source: <user brief and repository context>

## Vision and users
<Problem, intended users, and value>

## Core capabilities
### <Area>
- <Capability>

## Primary user flows
### <Flow>
1. <User action>
2. <System response>

## Technical signals
- <Explicit preference, integration, or repository constraint>

## Open decisions and assumptions
- <Decision needed or reversible assumption>

## Explicit exclusions
- <Out-of-scope item>

## Success criteria
- [ ] <Observable outcome>
```

Rules:

- Stay under 500 lines.
- Preserve the user's language and intent.
- Do not silently turn implications into requirements.
- Flag uncertainty; defer detailed implementation decisions to discovery.

## Research file

```markdown
# <Domain> — Research

Wave: First | Implementation
Date: <date>
Status: Complete

## Question
<What this research needed to decide>

## Summary
<Concise conclusion>

## Findings
### <Category>
<Specific, sourced findings. Include versions/dates when unstable.>

## Recommended approach
1. <Recommendation and reason>

## Alternatives
| Option | Advantages | Risks | Verdict |
|---|---|---|---|
| <A> | | | |

## Pitfalls and edge cases
- <Risk and mitigation>

## Implementation and verification implications
- <What downstream planning must do>

## Sources
- <Primary-source URL or local file path>
```

Rules:

- Distinguish sourced fact, repository evidence, and inference.
- Prefer primary sources for current technical facts.
- Do not write secrets or copy large source passages.

## DISCOVERY.md

```markdown
# <Project> — Discovery

Created: <date>
Status: In Progress | Complete
Authority: Latest user instruction and AGENTS.md override this document

## Decisions

### Product and scope
**D1 — <Decision question>**
Decision: <Answer, explicit user choice, or documented assumption>
Source: <user | repository | inference>
Impact: <What this constrains>

### Users and workflows
**D2 — ...**

### Data and contracts
**D3 — ...**

### Integrations and failure behavior
**D4 — ...**

### Security and secrets
**D5 — ...**

### UX, accessibility, and platforms
**D6 — ...**

### Performance, cost, and concurrency
**D7 — ...**

### Testing, deployment, and monitoring
**D8 — ...**

## Assumptions
- <Reversible assumption and validation plan>

## Deferred decisions
- <Decision, owner, and earliest point it must be resolved>

## Explicit exclusions
- <Out-of-scope item>

## Completeness audit
| Area | Complete? | Evidence or gap |
|---|---|---|
| Scope | yes/no | |
| User workflow | yes/no | |
| Data/contracts | yes/no | |
| Integrations/failures | yes/no | |
| Security/secrets | yes/no | |
| UX/accessibility | yes/no | |
| Performance/cost | yes/no | |
| Testing/deployment | yes/no | |
```

Rules:

- Number every material decision.
- Record the source of inferred decisions.
- Ask the user only for decisions that cannot safely be inferred.
- `Complete` means downstream implementation will not guess about material behavior.
