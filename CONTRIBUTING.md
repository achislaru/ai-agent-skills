# Contribuții

Un skill nou se adaugă sub `skills/<nume>/`, cu un ID identic cu valoarea
`name:` din frontmatter. Un skill pentru o singură platformă păstrează
`SKILL.md` direct la rădăcina directorului:

```text
SKILL.md      instrucțiunile autonome
references/   detalii încărcate condițional, dacă sunt necesare
scripts/      automatizări reutilizabile, dacă sunt necesare
assets/       fișiere copiate în output, dacă sunt necesare
```

Pentru skill-urile cu runtime comun sau distribuții multiple, structura
recomandată este:

```text
core/          implementarea comună, dacă există
bootstrap/     doctor și installer pentru dependențe
claude-code/   distribuția Claude Code
codex/         distribuția Codex
README.md      scop, instalare, limite și exemple
```

Un skill exclusiv procedural poate păstra distribuții autonome în
`claude-code/` și `codex/`, fără directoare `core/` sau `bootstrap/`, dacă nu
există cod ori dependențe comune reale. Fiecare platform path declarat în
`catalog.json` trebuie să conțină propriul `SKILL.md` și să rămână autonom după
instalare.

## Cod terț și licențiere

Pentru cod sau skill-uri preluate din alt repository:

1. Verificați o licență explicită înainte de copiere; faptul că un repository
   este public nu acordă singur drepturi de redistribuire.
2. Înregistrați identificatorul proiectului, commitul exact și dovada licenței
   în `THIRD_PARTY_NOTICES.md`, fără linkuri promoționale.
3. Nu copiați directorul `.git`, secrete, build artifacts ori date reale.
4. Păstrați codul upstream separat de adaptările platformei, când diferențele
   sunt semnificative.
5. Adăugați limite explicite pentru mesaje, publicări, deploy, costuri,
   credențiale, ștergeri și alte efecte externe.
6. Fiecare import devine un ID separat în `catalog.json`; un installer comun
   poate doar să selecteze distribuția și trebuie să ofere `--dry-run`.
   Nu executați automat instalatoarele upstream sau bootstrap-ul unui CLI.
7. Fiecare distribuție autonomă trebuie să includă propria notificare de
   licență, astfel încât aceasta să rămână prezentă când skill-ul este copiat
   separat de repository.

## Cerințe

1. Nu includeți secrete, credențiale sau date personale reale.
2. Installerul trebuie să aibă mod diagnostic și `--dry-run`.
3. Nu suprascrieți o instalare existentă care indică spre alt repository.
4. Dependențele mari sau de sistem trebuie explicate înainte de instalare.
5. Ambele variante trebuie validate pe structura platformei lor.
6. Adăugați teste pentru invarianta principală, nu doar pentru textul generat.
7. `path`, platform paths și frontmatter `name:` trebuie să rămână coerente cu
   ID-ul din `catalog.json`.

Rulați înainte de commit:

```bash
python3 -m pytest -q tests
bash -n install.sh
```
