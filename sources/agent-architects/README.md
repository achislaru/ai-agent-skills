# Proveniența importurilor Agent Architects

Acest director păstrează dovezile de proveniență și audit pentru resursele
descoperite în cursul „Tools and Skills” al comunității Agent Architects. Nu
este un skill instalabil și nu este o unitate de distribuție.

Rezultatul auditului:

- 13 repository-uri cu licență MIT declarată au fost importate la commituri
  fixe;
- 6 repository-uri publice fără licență au rămas numai referințe externe;
- 5 ghiduri distribuite numai prin Skool/Google Docs nu au fost republicate;
- cele 13 surse importate produc 43 de ID-uri distincte în `catalog.json`;
- `one-big-feature` are distribuții separate pentru Claude Code și Codex;
- cele 31 de componente CLI sunt catalogate individual;
- cele cinci workflow-uri dependente ale Short-Form Video Transcriber au fost
  consolidate într-un singur skill cu references condiționale.

## Dovezi

- [manifest.json](manifest.json) — URL, commit, licență, platforme și ID-urile
  de skill rezultate pentru fiecare sursă;
- [UPSTREAM.md](UPSTREAM.md) — tabelul commiturilor și dovezilor de licență;
- [AUDIT.md](AUDIT.md) — compatibilitate, limite de siguranță și verificări;
- [cli-agent-tools/](cli-agent-tools/) — metadatele upstream ale celor 31 de
  skill-uri CLI;
- [short-form-video-transcriber-skillify.md](short-form-video-transcriber-skillify.md)
  — workflow upstream păstrat ca dovadă, dar nepublicat ca skill global deoarece
  transforma automat transcripturi nevalidate în instrucțiuni persistente.
- `gws-meta-workflows-upstream.md`, `multi-openclaw-agents-upstream.md` și
  `programmatic-mcp-upstream.md` — entrypoint-uri lungi păstrate ca snapshot-uri
  de proveniență după ce distribuțiile publice au fost reduse la routere
  autonome cu references locale și limite explicite.

## Surse importate și rezultate

| Sursă upstream | ID-uri publicate |
| --- | --- |
| `autoresearch-anything` | `autoresearch-anything` |
| `blotato-posting` | `blotato-posting` |
| `cli-agent-tools` | 31 de ID-uri `*-cli`, enumerate în `manifest.json` |
| `dream-skill` | `dream` |
| `gws-meta-workflows` | `gws-meta-workflows` |
| `multi-openclaw-agents` | `multi-openclaw-agents` |
| `multimodal-rag` | `multimodal-rag` |
| `one-big-feature` | `one-big-feature` (Claude Code și Codex) |
| `programmatic-mcp-skill` | `programmatic-mcp` |
| `reminder-processor-skill` | `reminder-processor` |
| `short-form-video-transcriber` | `short-form-video-transcriber` |
| `skill-optimizer` | `skill-optimizer` |
| `social-media-insights` | `social-media-insights` |

Fișierele runtime se află exclusiv în `skills/<id>/`; acest director nu trebuie
adăugat în `~/.codex/skills`, `~/.claude/skills` sau `~/.openclaw/skills`.

## Resurse păstrate numai ca referințe

Repository-uri publice fără licență declarată:

- `claude-code-memory-skill`
- `nano-banana-2-skill`
- `general-task-agent-orchestration`
- `ai-content-pipeline`
- `infisical-skill`
- `local-ultrareview`

Ghiduri fără repository public și fără licență separată:

- OpenClaw Reliability Guide
- StatusLine Builder
- Claude Code `/schedule` Guide
- Claude Managed Agents
- Agent Security Audit

URL-urile sunt păstrate în `manifest.json`. Republicarea conținutului necesită
o licență explicită sau permisiunea autorului.
