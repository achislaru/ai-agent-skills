# Audit tehnic și de distribuție

Data evaluării: 27 august 2026.

## Concluzie

Catalogul este valoros, dar nu poate fi publicat integral prin simpla clonare.
Din 24 de resurse, 13 au o declarație MIT verificabilă, 6 repository-uri nu au
licență, iar 5 sunt documente fără pachet public. Doar One Big Feature declară
explicit compatibilitate multi-harness și a justificat o adaptare Codex nativă
în această versiune.

## Probleme găsite

### Licențiere

- Șase repository-uri publice nu oferă permisiune explicită de copiere,
  modificare și redistribuire.
- Mai multe proiecte declară „MIT” doar în README, fără textul complet al
  licenței. Au fost importate cu commit și dovadă înregistrate; pentru un
  program formal de redistribuire se recomandă solicitarea unui fișier LICENSE
  upstream.

### Compatibilitate

- Majoritatea skill-urilor presupun Claude Code, comenzi slash, `~/.claude/`,
  JSONL-ul Claude sau hook-uri Claude.
- Reminder Processor depinde de Claude Desktop Cowork și controlul macOS.
- Multi OpenClaw Agents este destinat OpenClaw, nu Codex sau Claude Code.
- CLI Agent Tools și Short Form Video Transcriber sunt colecții/proiecte, nu un
  singur skill instalabil global.
- Social Media Insights nu avea frontmatter, iar Dream, One Big Feature, Skill
  Optimizer și cele cinci skill-uri de transcriere foloseau chei de frontmatter
  incompatibile cu validatorul Codex. Acestea au fost normalizate fără a schimba
  logica workflow-urilor.

### Siguranță

Au fost identificate fluxuri care:

- publică în social media;
- trimit sau răspund la e-mail și schimbă calendarul;
- rulează experimente persistente și deploy-uri;
- marchează remindere drept finalizate;
- apelează MCP direct, ocolind raționamentul pe fiecare call;
- citesc transcripturi și memorie;
- trimit documente către Gemini pentru extragere/embedding;
- instalează CLI-uri global sau folosesc instalatoare remote.

Skill-urile instalabile relevante au primit secțiuni de guardrails. Colecțiile
cu multe executabile upstream nu sunt rulate de installerul nostru.

## Modificări locale ale snapshot-urilor

- `autoresearch-anything/SKILL.md`: buget, stop conditions, autorizare externă.
- `blotato-posting/SKILL.md`: confirmare înainte de publicare și protecția cheii.
- `dream-skill/SKILL.md`: transcripturi, backup, hook și cleanup controlat.
- `gws-meta-workflows/SKILL.md`: read-only first, OAuth minim și confirmări.
- `multi-openclaw-agents/SKILL.md`: tokenuri, rutare și least privilege.
- `multimodal-rag/SKILL.md`: clarificarea transmisiei către Gemini și PII.
- `programmatic-mcp-skill/SKILL.md`: allow-list, batch cap și write gates.
- `reminder-processor/SKILL.md`: separarea citirii de completarea reminderelor.
- `skill-optimizer/SKILL.md`: protecția transcripturilor și diff review.
- `social-media-insights/SKILL.md`: frontmatter, costuri, scraping și PII.
- `one-big-feature`, `dream`, `skill-optimizer` și skill-urile transcriber:
  normalizarea metadatelor de frontmatter.

## Verificare

- toate cele 48 de fișiere `SKILL.md` din colecție trec `quick_validate.py`;
- toate scripturile shell trec `bash -n`;
- fișierele Python au fost compilate sintactic fără erori;
- `manifest.json` și `catalog.json` sunt JSON valid;
- installerul a fost verificat pentru Codex, Claude Code și OpenClaw și este
  idempotent;
- suita repository-ului trece integral.

Nu au fost rulate integrațiile live care cer conturi, API-uri, upload, scraping,
Google Workspace, Blotato, Apify, Gemini sau OpenClaw. Acestea necesită
credenciale, costuri și autorizare distinctă.
