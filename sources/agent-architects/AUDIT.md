# Audit tehnic al importurilor

Data evaluării inițiale: 27 august 2026. Structura de distribuție a fost
reevaluată la 30 august 2026.

## Concluzie

Cele 13 repository-uri licențiate nu reprezintă un singur produs instalabil.
După separare, ele produc 43 de ID-uri de skill și 44 de distribuții de
platformă: 31 skill-uri CLI, 11 skill-uri procedurale, un transcriber consolidat
și distribuția Codex suplimentară pentru `one-big-feature`.

Agent Architects este păstrat numai ca sursă de proveniență. Runtime-ul se află
în `skills/<id>/`, iar fiecare platform path din `catalog.json` conține propriul
`SKILL.md`.

## Licențiere

- 13 repository-uri au o declarație MIT verificabilă la commitul înregistrat.
- 6 repository-uri publice fără licență nu au fost copiate.
- 5 documente fără repository public și fără licență separată nu au fost
  republicate.
- Mai multe surse declară MIT numai în README. Manifestul păstrează această
  limitare explicită; pentru redistribuire formală se recomandă un fișier
  `LICENSE` upstream.

## Decizii de distribuție

- Cele 31 de directoare `cli-agent-tools/tools/*` sunt intrări individuale în
  catalog, cu ID identic cu `name:` din frontmatter.
- Scripturile care instalează utilitare externe au fost mutate la
  `bootstrap/install-tool.sh`; installerul de skill-uri nu le execută.
- Cele cinci workflow-uri Short-Form Video Transcriber aveau nume globale prea
  generale și depindeau de același proiect Python. Au fost consolidate într-un
  singur `short-form-video-transcriber`, cu patru references încărcate
  condiționat.
- Workflow-ul upstream `skillify` este păstrat ca dovadă, dar nu este publicat:
  un transcript nevalidat nu devine automat instrucțiune persistentă.
- Reminder Processor este declarat corect ca `claude-desktop-cowork`, nu ca
  `claude-code`.
- `one-big-feature` rămâne un singur ID, cu distribuții Claude Code și Codex.

## Limite de siguranță

Au fost identificate fluxuri care publică, trimit mesaje, schimbă calendare,
rulează deploy-uri, marchează remindere, apelează MCP direct, citesc
transcripturi, trimit documente către servicii externe sau instalează utilitare
de sistem.

Distribuțiile publicate păstrează limite de autorizare. Skill-urile CLI au o
secțiune comună care cere confirmarea identității și a țintei, începe cu
inspecție read-only, separă instalarea utilitarului și protejează secretele.
Installerul catalogului creează numai symlink-uri, oferă `--dry-run` și refuză
să înlocuiască datele utilizatorului. Migrarea unui link vechi este opt-in și
acceptă numai combinația exactă skill/platformă/cale legacy.

## Modificări locale relevante

- `autoresearch-anything`: buget, stop conditions și autorizare externă.
- `blotato-posting`: contractul public a fost aliniat la implementarea reală,
  exclusiv video, cu confirmare înainte de publicare și protecția cheii.
- `dream`: un singur proiect explicit, stare externă, router scurt, backup și
  hook persistent opt-in care funcționează și prin symlink.
- `gws-meta-workflows`: router autonom către șase references locale, discovery
  prin `gws help`, read-only first, OAuth minim și confirmări.
- `multi-openclaw-agents`: router către documentația inclusă, tokenuri,
  izolare, rutare și least privilege.
- `multimodal-rag`: procesare Gemini declarată ca remote, cheie numai în runtime,
  mediu Python izolat și fără instalări globale automate.
- `programmatic-mcp`: entrypoint redus la router, allow-list, batch cap,
  validarea schemelor și write gates.
- `reminder-processor`: separarea citirii de completarea reminderelor,
  identificator stabil în loc de titlu parțial și installer ne-distructiv.
- `short-form-video-transcriber`: un singur entrypoint și CLI, scop TikTok
  explicit, batch finit, transcriere locală implicită și sumarizare Anthropic
  doar prin opt-in și import lazy.
- `skill-optimizer`: protecția transcripturilor și diff review.
- `social-media-insights`: acces Apify live opt-in, limită hard de 50 postări,
  dependențe explicite, PII și output în workspace.
- skill-urile CLI: descrieri discriminatorii, eliminarea preferinței forțate
  față de MCP, exemple fără tokenuri și separarea bootstrap-ului extern.

## Probleme upstream care rămân delimitate

- integrațiile live Blotato, Google Workspace, Apify, Gemini, OpenClaw și
  Reminders nu sunt validate fără conturi și autorizare distinctă;
- unele instalatoare upstream folosesc Homebrew, npm, pip, apt, `sudo` sau
  instalatoare remote; prezența lor nu autorizează execuția;
- sumarizarea Anthropic a transcriberului și procesarea Gemini/Apify rămân
  integrări externe opționale, neverificate fără conturi și consimțământ;
- mai multe skill-uri rămân specifice Claude Code și nu trebuie prezentate ca
  distribuții Codex.

## Verificare

Rezultatele verificării din 30 august 2026:

- 45 ID-uri unice în catalog, dintre care 43 provin din aceste importuri;
- 48 de distribuții `SKILL.md` în întreg repository-ul;
- toate cele 44 de distribuții provenite din Agent Architects trec validatorul
  `quick_validate.py`;
- coerența ID → platform path → frontmatter `name:` este verificată automat;
- cele 13 commituri și 11 resurse reference-only sunt păstrate în manifest;
- 46 de scripturi shell trec `bash -n`;
- 6 fișiere JSON și 86 de fișiere Python sunt valide sintactic;
- 78 de linkuri Markdown locale din conținutul modificat/restructurat se rezolvă;
- suita repository-ului raportează `57 passed`;
- suita Short-Form Video Transcriber raportează `37 passed, 6 skipped`; cele șase
  teste de integrare live rămân dezactivate offline;
- toate cele 48 de distribuții din catalog trec `--dry-run` fără a crea
  directoarele de instalare;
- testele acoperă `--dry-run`, idempotency, refuzul suprascrierii, traversal,
  migrarea exactă a unui symlink legacy, wrappers prin symlink, limitele de
  credentiale, scope-ul Dream și modurile Short-Form.

Nu se rulează în verificarea offline operațiuni live, upload, scraping, deploy,
mesaje, costuri, modificări de calendar/remindere sau instalări de sistem.
