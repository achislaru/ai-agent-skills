# Agent Architects — colecție de skill-uri analizate

Această colecție inventariază resursele din cursul „Tools and Skills” al
comunității Agent Architects. Am verificat pagina Skool, repository-urile
publice, licențele, structura skill-urilor și operațiunile cu risc.

Rezultatul nu este o clonare oarbă:

- 13 repository-uri cu licență MIT declarată au fost importate ca snapshot-uri;
- 6 repository-uri publice fără licență au rămas doar referințe externe;
- 5 ghiduri distribuite numai prin Skool/Google Docs nu au fost republicate;
- „One Big Feature” are și o distribuție Codex nativă, cu instrucțiuni
  principale în română și stare în `.codex/`;
- skill-urile cu efecte externe au primit limite locale de autorizare și
  protecție a secretelor.

Commiturile și dovezile de licență sunt în [UPSTREAM.md](UPSTREAM.md), iar
inventarul machine-readable este în [manifest.json](manifest.json). Concluziile
tehnice și modificările locale sunt documentate în [AUDIT.md](AUDIT.md).

## Skill-uri importate

| Skill | Mediu recomandat | Risc principal | Ce face |
| --- | --- | --- | --- |
| Autoresearch Anything | Claude Code | experimente, costuri, deploy | Optimizează continuu o metrică măsurabilă |
| Blotato Posting | Claude Code | publicare în numele utilizatorului | Postează conținut pe mai multe platforme |
| CLI Agent Tools | Colecție/manual | infrastructură și deploy | Peste 30 de skill-uri pentru CLI-uri populare |
| Dream | Claude Code | transcripturi și hook automat | Consolidează memoria agentului |
| GWS Meta-Workflows | Claude Code | e-mail, calendar, fișiere | Automatizări Google Workspace cu `gws` |
| Multi OpenClaw Agents | OpenClaw | conturi, boți și rutare | Configurează mai mulți agenți OpenClaw |
| Multimodal RAG | Claude Code | documente private și API extern | Indexează local fișiere multimodale |
| One Big Feature | Claude Code și Codex | branch-uri, integrare, merge | Orchestrează implementarea unei funcționalități mari |
| Programmatic MCP | Claude Code | ocolirea raționamentului agentului | Apelează direct tool-uri MCP din scripturi |
| Reminder Processor | Claude Desktop/Cowork | marchează reminder-ele finalizate | Procesează task-uri din Apple Reminders |
| Short Form Video Transcriber | Proiect Claude Code | descărcări și drepturi de autor | Descarcă, transcrie și rezumă clipuri |
| Skill Optimizer | Claude Code | transcripturi sensibile | Evaluează execuția unui skill din JSONL |
| Social Media Insights | Claude Code | scraping, tokenuri și costuri | Analizează conținut social în 17 pași |

Snapshot-urile sunt în [`upstream/`](upstream/). Ele păstrează structura
autorilor, cu modificări locale minime și marcate pentru siguranță și
compatibilitate.

## Distribuția Codex: One Big Feature

Varianta din [`codex/one-big-feature/`](codex/one-big-feature/) transformă cele
cinci comenzi slash în faze Codex native:

```text
orchestrare → plan → specificații → implementare → review loop → aprobare umană
```

Folosește subagenți Codex numai pentru muncă delimitată, ține toate artefactele
în `.codex/one-big-feature/<slug>/` și cere aprobare explicită înainte de merge,
deploy sau alte acțiuni ireversibile.

## Instalare

Vezi skill-urile instalabile:

```bash
./skills/agent-architects/install.sh --list
```

Instalează One Big Feature pentru Codex:

```bash
./skills/agent-architects/install.sh \
  --skill one-big-feature \
  --platform codex
```

Exemplu Claude Code:

```bash
./skills/agent-architects/install.sh \
  --skill autoresearch-anything \
  --platform claude-code
```

Exemplu OpenClaw:

```bash
./skills/agent-architects/install.sh \
  --skill multi-openclaw-agents \
  --platform openclaw
```

Adaugă `--dry-run` pentru a vedea schimbările fără instalare. Installerul
creează numai linkuri simbolice și refuză să înlocuiască o cale existentă.

`cli-agent-tools` și `short-form-video-transcriber` sunt proiecte/colecții, nu
un singur skill global; folosește instrucțiunile lor după ce inspectezi exact
componentele de care ai nevoie.

## Limite de siguranță

- Instalarea unui skill nu autorizează postări, mesaje, deploy-uri, tranzacții,
  conturi, chei API, ștergeri sau modificări de infrastructură.
- Nu introduce secrete în prompturi, documentație, commit-uri ori fișiere de
  configurare versionate.
- Rulează mai întâi operațiuni read-only sau `--dry-run`, apoi confirmă ținta și
  efectul oricărei mutații externe.
- Transcripturile, memoria, documentele RAG și datele sociale pot conține date
  personale; păstrează-le local și limitează scopul înainte de analiză.
- Exemplele upstream cu `sudo`, instalatoare remote sau deploy sunt exemple,
  nu permisiune de execuție.

## Resurse neimportate

Repository-uri publice fără licență declarată:

- `claude-code-memory-skill`
- `nano-banana-2-skill`
- `general-task-agent-orchestration`
- `ai-content-pipeline`
- `infisical-skill`
- `local-ultrareview`

Ghiduri fără repository public/licență separată:

- OpenClaw Reliability Guide
- StatusLine Builder
- Claude Code `/schedule` Guide
- Claude Managed Agents
- Agent Security Audit

Acestea sunt păstrate ca linkuri și metadate în `manifest.json`. Pentru o copie
publicată este necesară o licență explicită sau permisiunea autorului.
