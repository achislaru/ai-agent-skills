# GDPR / Sensitive Data Guard

Skill pentru procesarea controlată a documentelor cu date personale sau
categorii speciale. Motorul detectează și clasifică PII, impune ruta certificată,
pseudonimizează conținutul destinat cloud-ului și se oprește dacă PII validat a
rămas în ieșire.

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

## Verificarea stack-ului

Diagnostic fără modificări:

```bash
python3 skills/gdpr/bootstrap/doctor.py --platform both --json
```

Instalare/reparare:

```bash
./install.sh --platform both
```

La prima instalare, persoana vede exact ce lipsește. Pachetele din mediul izolat
se instalează automat; instalarea de sistem și descărcarea modelului local cer
confirmare. `--dry-run` arată pașii fără să modifice calculatorul.

Stack verificat:

- Python 3.11+ și suport `venv`;
- runtime-ul izolat și pachetul `sensitive-data-guard`;
- modelul spaCy `ro_core_news_lg`;
- Ollama local pe `127.0.0.1:11434`;
- modelul local configurat prin `SDG_LOCAL_MODEL`;
- launcher-ele `sdg` și `sdg-ingest-hook`;
- linkul skill-ului pentru platforma aleasă;
- pașaportul de certificare `sdg`.

Modelul implicit este `gemma3:27b`. Poate fi schimbat înainte de instalare:

```bash
SDG_LOCAL_MODEL="gemma3:12b" ./install.sh --platform codex
```

Modelul ales trebuie să treacă benchmark-ul înainte ca ruta locală să fie
activată.

## Limite

- Datele deja lipite într-o conversație cloud nu pot fi retrase de skill.
- Criptarea discului și hardware-ul insuficient nu sunt „reparate” prin
  slăbirea politicii; ruta PII rămâne dezactivată.
- Prima versiune a bootstrap-ului automat suportă macOS și Linux. Pe Windows se
  recomandă WSL2 sau instalarea manuală a componentelor.

Detalii: [arhitectură](core/docs/architecture.md),
[protocoale](core/docs/protocol-authoring.md) și
[DPIA](core/docs/dpia-template.md).
