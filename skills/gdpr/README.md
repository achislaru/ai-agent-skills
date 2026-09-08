# GDPR / Sensitive Data Guard

Skill pentru procesarea controlată a documentelor cu date personale sau
categorii speciale. Motorul detectează și clasifică PII, impune ruta certificată,
pseudonimizează conținutul destinat cloud-ului și se oprește dacă PII validat a
rămas în ieșire.

**Stare: beta.** Pentru instalare, urmează [ghidul pas cu pas](#instalare-pas-cu-pas).
Această pagină poate fi distribuită direct persoanelor care vor să instaleze
GDPR / Sensitive Data Guard.

## Variante

- [Claude Code](claude-code/SKILL.md): skill personal cu hook
  `UserPromptSubmit` pentru fișiere provenite din Telegram/Slack.
- [Codex](codex/SKILL.md): skill care ține fișierele brute și rezultatele
  restaurate în afara transcriptului cloud.

Ambele variante folosesc același motor din [core](core/) și același bootstrap.

## Cum funcționează, pe scurt

```mermaid
flowchart TD
    A[Utilizatorul indică un fișier local] --> B[Doctor: verifică instalația]
    B -->|Lipsește ceva| C[Installer: cere acord și instalează]
    C --> B
    B -->|Totul este pregătit| D[SDG detectează și clasifică datele]
    D -->|Date speciale / sensibile| E[Procesare numai locală cu Ollama]
    D -->|Date personale obișnuite| F[Pseudonimizare și reverificare]
    F -->|Au rămas date identificabile| G[STOP — nimic nu pleacă]
    F -->|Conținut sigur| H[Procesare cloud permisă]
    E --> I[Rezultat salvat local]
    H --> J[Valorile reale sunt restaurate local]
    J --> I
```

Skill-ul nu decide „după impresie”. Mai întâi verifică dacă există o rută
tehnică certificată, apoi folosește un protocol de lucru potrivit documentului.
Un eșec sau codul `2` înseamnă oprire, nu o invitație de a ocoli protecția.

## Exemple practice

- Un recrutor analizează CV-uri: numele și contactele sunt înlocuite înainte ca
  textul permis să ajungă la un model cloud; lista finală este restaurată local.
- Un contabil verifică facturi: CUI/IDNO, IBAN, telefon și adrese sunt detectate,
  iar protocolul decide dacă documentul poate fi pseudonimizat sau rămâne local.
- Un specialist HR lucrează cu salarii ori informații medicale: documentul este
  procesat numai de modelul local și nu apare în conversația cloud.
- Un jurist verifică un contract: skill-ul păstrează părțile identificabile local,
  trimite în cloud doar versiunea pseudonimizată și salvează rezultatul restaurat
  într-un fișier privat.
- Un cursant exersează pe date sintetice: poate vedea fiecare etapă fără să
  folosească datele reale ale unei persoane.

## Instalare pas cu pas

### 1. Pregătește calculatorul

Ai nevoie de:

- **Claude Code sau Codex**, instalat și funcțional pe calculator;
- **macOS sau Linux**, cu terminal Bash/Zsh; pentru Windows, vezi indicațiile
  WSL2 de mai jos;
- **[Git](https://git-scm.com/downloads/)** pentru descărcarea repository-ului;
- **[Python 3.11+](https://www.python.org/downloads/)** cu suport `venv`;
  verificările automate ale proiectului rulează pe Python 3.11 și 3.12;
- conexiune la internet pentru prima instalare, spațiu liber și memorie RAM
  suficiente pentru modelul local ales.

Installerul configurează mediul Python izolat, pachetele necesare, modelul
spaCy `ro_core_news_lg`, Ollama și modelul local. Pe macOS, instalarea automată
Ollama necesită Homebrew; dacă nu îl folosești, instalează și deschide
[Ollama](https://ollama.com/download) înainte de a continua.

**Modelul implicit este `gemma3:27b`** și descărcarea sa poate ocupa mulți GB.
Nu presupune că orice laptop îl poate rula. Installerul verifică separat
calculatorul și modelul înainte de activarea rutei locale. Criptarea discului
este una dintre condițiile pentru activarea rutelor cu date personale.

**Windows:** pregătește un mediu [WSL2 conform ghidului Microsoft](https://learn.microsoft.com/en-us/windows/wsl/install).
Rulează comenzile de mai jos în terminalul Linux din WSL, cu Git, Python și
agentul instalate în același mediu. O instalare în WSL nu înregistrează automat
skill-ul într-o aplicație care rulează separat în Windows. Bootstrap-ul nativ
Windows nu este inclus; disponibilitatea rutelor cu date personale depinde și
de verificările calculatorului.

### 2. Descarcă fișierele într-un loc permanent

Deschide terminalul într-un director în care vrei să păstrezi proiectul și rulează:

```bash
git clone https://github.com/achislaru/ai-agent-skills.git
cd ai-agent-skills
```

Dacă ai descărcat deja repository-ul, intră în directorul său existent.
Comenzile următoare se rulează din rădăcina `ai-agent-skills`.

Descărcarea include întregul repository, dar **`install.sh` instalează numai
GDPR / Sensitive Data Guard și dependențele lui**. Pentru o instalare completă,
folosește acest installer: copierea unui `SKILL.md` sau comanda generică
`install-skill.sh --skill gdpr` nu configurează motorul și modelele necesare.

**Păstrează directorul în același loc după instalare.** Skill-ul și runtime-ul
folosesc linkuri către aceste fișiere; ștergerea sau mutarea lor poate întrerupe
funcționarea. Evită instalarea dintr-un director temporar.

### 3. Alege platforma și instalează

Pentru **Codex**, poți vedea mai întâi planul, fără instalare:

```bash
./install.sh --platform codex --dry-run
```

Apoi rulează comanda pentru platforma pe care o folosești:

```bash
# Codex
./install.sh --platform codex
```

```bash
# Claude Code
./install.sh --platform claude-code
```

```bash
# Ambele, dacă le folosești pe același calculator
./install.sh --platform both
```

Poți adăuga `--dry-run` și comenzilor pentru Claude Code sau pentru ambele
platforme. Python 3.11+ trebuie să fie disponibil pentru această verificare.

La instalare, pachetele din mediul Python izolat se descarcă automat.
Instalarea Ollama la nivel de sistem și descărcarea modelului local cer
confirmare în terminal. Citește solicitarea și răspunde `da` dacă ești de acord.
Opțiunea `--yes` acceptă automat etapele care cer confirmare; folosește-o numai
după ce ai verificat planul. Durata depinde de conexiune și de calculator.

Pentru a încerca un model mai mic, specifică-l explicit, de exemplu:

```bash
export SDG_LOCAL_MODEL="gemma3:12b"
./install.sh --platform codex --model "$SDG_LOCAL_MODEL"
```

Și acest model trebuie să treacă benchmark-ul local. Alegerea lui nu garantează
activarea rutei locale. Păstrează aceeași variabilă `SDG_LOCAL_MODEL` în mediul
agentului și în sesiunile viitoare, de exemplu prin configurația shell-ului
descrisă la pasul 5. Poți specifica modelul și prin `--model` la diagnostic sau
reinstalare. În lipsa opțiunii și a variabilei, se folosește `gemma3:27b`.

### 4. Verifică instalația și rutele disponibile

După instalare, rulează diagnosticul cu Python din mediul creat de installer:

```bash
./skills/gdpr/.runtime/venv/bin/python skills/gdpr/bootstrap/doctor.py \
  --platform codex --json --strict
```

Înlocuiește `codex` cu `claude-code` sau `both`, după alegerea de la instalare.
Dacă ai ales `gemma3:12b`, adaugă și `--model gemma3:12b`.
Comanda este doar de diagnostic; rezultatul așteptat este `"ready": true`.
Un rezultat `"ready": false` sau codul de ieșire `2` înseamnă că trebuie
remediate elementele din lista `missing`.

Verifică apoi ce rute de procesare au fost activate:

```bash
./skills/gdpr/.runtime/venv/bin/sdg preflight
```

Rezultatul trebuie să aibă `"ok": true`. Verifică și `paths_enabled`:
`local` este necesar pentru procesarea locală a datelor sensibile, iar
`cloud_pseudonymized` pentru ruta cu pseudonimizare. Dacă apare numai
`cloud_direct`, rutele cu date personale sunt dezactivate. Un diagnostic
reușit sau mesajul de final al installerului nu înlocuiește această verificare.

Comenzile de mai sus folosesc locația implicită a runtime-ului. Dacă ai setat
`SDG_RUNTIME_DIR`, folosește în schimb subdirectorul său `venv/bin`.

### 5. Folosește skill-ul în agent

Installerul creează comenzile `sdg` și `sdg-ingest-hook` în `~/.local/bin`.
Acest director trebuie să fie în `PATH` al mediului în care rulează agentul.
Pentru terminalul curent:

```bash
export PATH="$HOME/.local/bin:$PATH"
command -v sdg
command -v sdg-ingest-hook
```

Pentru sesiunile viitoare, adaugă aceeași linie `export` în fișierul de
configurare al shell-ului (`~/.zshrc` pentru Zsh sau `~/.bashrc` pentru Bash).
Dacă ai configurat `SDG_BIN_DIR`, folosește acel director. Relansează agentul
cu mediul actualizat; o aplicație pornită separat poate avea alt `PATH`.

Deschide o sesiune nouă în Codex sau Claude Code și cere:

```text
Folosește skill-ul sensitive-data-guard. Verifică mai întâi instalația și
rutele disponibile, apoi ajută-mă să testez fluxul pe un fișier cu date
fictive, folosind un protocol potrivit. Nu afișa conținutul brut în conversație.
```

Începe cu date fictive. Pentru documente reale, indică un fișier local și
folosește fluxul controlat de skill; nu lipi date personale în conversația cloud.

### Dacă instalarea se oprește

| Mesaj sau situație | Ce faci |
| --- | --- |
| Git sau Python nu este găsit | Instalează componenta lipsă, redeschide terminalul și reia comanda. Pe Linux poate fi necesar și pachetul `python3-venv`. |
| Ollama nu răspunde | Deschide Ollama și verifică accesul local la `127.0.0.1:11434`, apoi reia diagnosticul. |
| Modelul nu încape în memorie sau nu trece benchmark-ul | Verifică resursele calculatorului; poți încerca explicit alt model și repeta verificările. |
| `Refusing to replace existing path/link` | Există deja o instalare în altă locație. Identifică sursa existentă înainte să modifici sau să ștergi ceva. |
| `sdg` nu este găsit de agent | Verifică `PATH` în mediul agentului, conform pasului 5. |
| `ready: false`, pașaport invalid sau ruta necesară lipsește | Urmează diagnosticul și reia instalarea cu aceeași platformă și același model. Nu procesa date personale până la activarea rutei necesare. |

## Limite

- Datele deja lipite într-o conversație cloud nu pot fi retrase de skill.
- Criptarea discului și hardware-ul insuficient nu sunt „reparate” prin
  slăbirea politicii; ruta PII rămâne dezactivată.
- Prima versiune a bootstrap-ului automat suportă macOS și Linux. Pe Windows se
  recomandă WSL2 sau instalarea manuală a componentelor.

Detalii: [arhitectură](core/docs/architecture.md),
[protocoale](core/docs/protocol-authoring.md) și
[DPIA](core/docs/dpia-template.md).
