# AI Agent Skills

Repository public pentru skill-uri reutilizabile, cu distribuții explicite
pentru Claude Code, Codex, Claude Desktop Cowork și OpenClaw.

## Catalog

### Skill-uri principale

| Skill | Platforme | Stare |
| --- | --- | --- |
| [GDPR / Sensitive Data Guard](skills/gdpr/README.md) | Claude Code, Codex | Beta |
| [M2C1 / Agentic Coding Loop](skills/m2c1/README.md) | Claude Code, Codex | Adaptare publică |
| [Autoresearch Anything](skills/autoresearch-anything/README.md) | Claude Code | Import auditat |
| [Blotato Posting](skills/blotato-posting/README.md) | Claude Code | Import auditat |
| [Dream](skills/dream/README.md) | Claude Code | Import auditat |
| [GWS Meta-Workflows](skills/gws-meta-workflows/README.md) | Claude Code | Import auditat |
| [Multi OpenClaw Agents](skills/multi-openclaw-agents/README.md) | OpenClaw | Import auditat |
| [Multimodal RAG](skills/multimodal-rag/README.md) | Claude Code | Import auditat |
| [One Big Feature](skills/one-big-feature/README.md) | Claude Code, Codex | Import + adaptare Codex |
| [Programmatic MCP](skills/programmatic-mcp/README.md) | Claude Code | Import auditat |
| [Reminder Processor](skills/reminder-processor/README.md) | Claude Desktop Cowork | Import auditat |
| [Short-Form Video Transcriber](skills/short-form-video-transcriber/README.md) | Claude Code | Workflow-uri consolidate |
| [Skill Optimizer](skills/skill-optimizer/README.md) | Claude Code | Import auditat |
| [Social Media Insights](skills/social-media-insights/README.md) | Claude Code | Import auditat |

### Skill-uri CLI

Fiecare intrare de mai jos este un skill instalabil separat. Scriptul său din
`bootstrap/install-tool.sh` instalează utilitarul extern și nu este executat de
installerul de skill-uri.

| Skill | Skill | Skill |
| --- | --- | --- |
| [AWS CLI](skills/aws-cli/SKILL.md) | [Azure CLI](skills/azure-cli/SKILL.md) | [Blender CLI](skills/blender-cli/SKILL.md) |
| [Docker CLI](skills/docker-cli/SKILL.md) | [FFmpeg CLI](skills/ffmpeg-cli/SKILL.md) | [Firebase CLI](skills/firebase-cli/SKILL.md) |
| [Fly.io CLI](skills/fly-cli/SKILL.md) | [Google Cloud CLI](skills/gcloud-cli/SKILL.md) | [GitHub Copilot CLI](skills/gh-copilot-cli/SKILL.md) |
| [GitHub CLI](skills/github-cli/SKILL.md) | [HTTPie CLI](skills/httpie-cli/SKILL.md) | [ImageMagick CLI](skills/imagemagick-cli/SKILL.md) |
| [jq CLI](skills/jq-cli/SKILL.md) | [kubectl CLI](skills/kubectl-cli/SKILL.md) | [Netlify CLI](skills/netlify-cli/SKILL.md) |
| [ngrok CLI](skills/ngrok-cli/SKILL.md) | [OpenCLI](skills/opencli-cli/SKILL.md) | [Pandoc CLI](skills/pandoc-cli/SKILL.md) |
| [PlanetScale CLI](skills/planetscale-cli/SKILL.md) | [Playwright CLI](skills/playwright-cli/SKILL.md) | [Railway CLI](skills/railway-cli/SKILL.md) |
| [Resend CLI](skills/resend-cli/SKILL.md) | [ripgrep CLI](skills/ripgrep-cli/SKILL.md) | [Stripe CLI](skills/stripe-cli/SKILL.md) |
| [Supabase CLI](skills/supabase-cli/SKILL.md) | [Terraform CLI](skills/terraform-cli/SKILL.md) | [Turso CLI](skills/turso-cli/SKILL.md) |
| [Twilio CLI](skills/twilio-cli/SKILL.md) | [Vercel CLI](skills/vercel-cli/SKILL.md) | [Wrangler CLI](skills/wrangler-cli/SKILL.md) |
| [yt-dlp CLI](skills/yt-dlp-cli/SKILL.md) |  |  |

Cele 13 repository-uri auditate din comunitatea Agent Architects sunt publicate
acum ca 43 de ID-uri de skill independente. `one-big-feature` are două
distribuții, iar cele cinci workflow-uri dependente ale transcriberului au fost
consolidate într-un singur skill autonom. Commiturile, licențele și resursele
care au rămas numai referințe sunt în
[`sources/agent-architects/`](sources/agent-architects/README.md).

Lista machine-readable completă este în [`catalog.json`](catalog.json).

## Instalare selectivă

Vezi toate skill-urile și platformele:

```bash
./install-skill.sh --list
```

Verifică o instalare fără modificări, apoi instalează skill-ul ales:

```bash
./install-skill.sh \
  --skill one-big-feature \
  --platform codex \
  --dry-run

./install-skill.sh \
  --skill one-big-feature \
  --platform codex
```

Installerul citește `catalog.json`, creează numai un link simbolic și refuză să
înlocuiască fișiere sau instalări care indică spre altă sursă. Migrarea unui
link vechi devenit invalid este opt-in: adaugă `--migrate-legacy`. Chiar și
atunci, linkul este înlocuit numai dacă ținta sa corespunde exact skill-ului și
platformei selectate.

Installerul complet pentru Sensitive Data Guard rămâne separat deoarece
verifică și dependențele runtime:

```bash
./install.sh --platform codex
# sau: claude-code / both
```

M2C1 are propriul installer procedural:

```bash
./skills/m2c1/install.sh --platform codex
# sau: claude-code / both
```

## Principii

- Fiecare ID din catalog indică o distribuție care conține propriul `SKILL.md`.
- Un diagnostic sau `--dry-run` nu modifică sistemul.
- Instalarea unui skill nu autorizează publicări, mesaje, deploy-uri, costuri,
  schimbări de infrastructură sau instalarea utilitarului extern descris.
- Nicio variantă nu reduce regulile de siguranță ca să funcționeze pe un sistem
  incomplet.
- Datele de test sunt sintetice; repository-ul nu conține PII real.

## Structură

```text
skills/
  <skill-id>/             skill autonom, de regulă cu SKILL.md la rădăcină
  one-big-feature/
    claude-code/          distribuția Claude Code
    codex/                distribuția Codex
  gdpr/                   runtime comun + două distribuții
  m2c1/                   două distribuții procedurale
sources/
  agent-architects/       proveniență, audit și resurse nepublicate
```

Consultați [CONTRIBUTING.md](CONTRIBUTING.md) înainte de a adăuga un skill nou.
Problemele de confidențialitate se raportează conform [SECURITY.md](SECURITY.md),
fără a include date personale reale într-un issue public.

## Licență

MIT — vezi [LICENSE](LICENSE). Importurile păstrează și dovezile de licență
înregistrate în manifestul de proveniență.
