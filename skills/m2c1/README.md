# M2C1 — dezvoltare software orchestrată cu agenți

M2C1 („Measure Twice, Cut Once”) transformă o idee descrisă liber într-un
proiect software planificat, implementat și verificat printr-un flux în 12
faze. Skill-ul creează artefacte persistente — PRD, cercetare, decizii,
planuri, task-uri și progres — astfel încât lucrul să poată continua după o
compactare de context sau într-o sesiune nouă.

Această distribuție pornește de la proiectul open-source
[grandamenium/m2c1](https://github.com/grandamenium/m2c1) și adaugă o variantă
nativă pentru Codex, instrucțiuni pentru publicul român și limite mai clare
pentru credențiale, costuri și acțiuni externe. Detaliile de proveniență sunt în
[UPSTREAM.md](UPSTREAM.md).

## Ce am păstrat și ce am schimbat

Am păstrat ideea centrală a proiectului: planificare înaintea implementării,
două valuri de cercetare când sunt utile, decizii persistente, task-uri
autonome și verificare la nivel de task, fază și produs. Distribuția Claude Code
include protocolul și toate cele opt șabloane upstream.

Am schimbat patru lucruri pentru utilizarea în ecosistemul nostru:

- am creat o variantă Codex nativă, fără `.claude/`, `/start` sau lansarea unui
  alt agent din shell;
- am înlocuit obligația universală Playwright cu verificarea potrivită
  produsului și mediului disponibil;
- am introdus limite explicite pentru secrete, costuri, deploy, push, merge,
  conturi și alte efecte externe;
- am permis marcarea fazelor fără valoare drept `not-needed`, cu motiv și
  dovadă, ca proiectele să nu producă documentație inutilă.

## Când este potrivit

Folosește M2C1 pentru:

- o aplicație nouă construită de la zero;
- o funcționalitate mare care implică mai multe componente;
- un proiect cu cercetare, integrații, dependențe și testare în mai multe etape;
- reluarea unui proiect lung, când starea trebuie păstrată în fișiere.

Nu îl folosi pentru un bug mic, un refactor local sau o modificare într-un
singur fișier. În aceste cazuri, protocolul adaugă mai multă ceremonie decât
valoare.

## Cele 12 faze

| Faza | Rezultat |
| ---: | --- |
| 0 | Inițializare și identificarea stării existente |
| 1 | Ideea este sintetizată într-un PRD |
| 2 | Cercetare inițială pe domenii independente |
| 3 | Decizii și întrebări de clarificare în `DISCOVERY.md` |
| 4 | Cercetare orientată spre implementare |
| 5 | Inventarul și configurarea instrumentelor necesare |
| 6 | Verificarea reală a instrumentelor și integrărilor |
| 7 | Împachetarea cunoștințelor reutilizabile în skill-uri de proiect |
| 8 | Punct de control pentru context și stare |
| 9 | Planul principal de implementare |
| 10 | Împărțirea planului în task-uri autonome |
| 11 | Revizie de coerență, dependențe, riscuri și testare |
| 12 | Runbook, progres și pregătirea execuției |

## Variante

- [Claude Code](claude-code/SKILL.md) păstrează protocolul original și
  convențiile `.claude/`, inclusiv șabloanele upstream.
- [Codex](codex/SKILL.md) folosește subagenții nativi Codex, starea
  `.codex/m2c1-<slug>/`, `AGENTS.md` și un `RUNBOOK.md`; nu lansează Claude Code
  și nu cere comanda `/start`.

## Instalare

Din rădăcina repository-ului:

```bash
./skills/m2c1/install.sh --platform codex
# sau
./skills/m2c1/install.sh --platform claude-code
# sau ambele
./skills/m2c1/install.sh --platform both
```

Poți vedea ce s-ar modifica fără să instalezi:

```bash
./skills/m2c1/install.sh --platform both --dry-run
```

Installerul creează linkuri simbolice și refuză să înlocuiască un fișier, un
folder sau un link care indică spre altă sursă.

## Utilizare

Într-un proiect software, formulează rezultatul dorit și constrângerile. De
exemplu:

```text
Folosește M2C1 pentru a construi o aplicație web de programări. Vreau un MVP
cu două roluri, plăți online și deploy pregătit pentru producție. Implementează
și verifică tot ce poate fi făcut local; cere-mi acordul înainte de orice
publicare sau operațiune care produce costuri.
```

În Codex poți invoca explicit `$m2c1-codex`. În Claude Code, skill-ul este
descoperit ca `m2c1`.

## Ce trebuie să știi înainte

- „Autonom” nu înseamnă că agentul primește automat dreptul de a face deploy,
  push, merge, cumpărături, conturi sau modificări în servicii externe.
- Cheile și parolele nu se scriu în PRD, task-uri, loguri ori commit-uri.
- Browser automation se folosește când produsul sau testarea o cere; varianta
  Codex nu tratează Playwright ca prerechizită universală.
- Fiecare fază trebuie să producă dovezi verificabile, nu doar documente.
- Rezultatul final depinde de accesul la instrumente, infrastructură și mediile
  pe care utilizatorul le-a pus explicit în scop.

## Structură

```text
skills/m2c1/
├── README.md
├── UPSTREAM.md
├── VERSION
├── install.sh
├── claude-code/   # sursa upstream + limite de siguranță
└── codex/         # adaptare nativă pentru Codex
```
