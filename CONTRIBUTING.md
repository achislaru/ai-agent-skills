# Contribuții

Un skill nou se adaugă sub `skills/<nume>/`. Pentru skill-urile cu runtime comun,
structura recomandată este:

```text
core/          implementarea comună, dacă există
bootstrap/     doctor și installer pentru dependențe
claude-code/   distribuția Claude Code
codex/         distribuția Codex
README.md      scop, instalare, limite și exemple
```

Un skill exclusiv procedural poate păstra distribuții autonome în
`claude-code/` și `codex/`, fără directoare `core/` sau `bootstrap/`, dacă nu
există cod ori dependențe comune reale. Fiecare distribuție trebuie să rămână
autonomă după instalare.

## Importuri comunitare

Pentru cod sau skill-uri preluate din alt repository:

1. Verificați o licență explicită înainte de copiere; un repository public fără
   licență rămâne numai link extern.
2. Înregistrați URL-ul, commitul exact și dovada licenței într-un manifest sau
   fișier de atribuire.
3. Nu copiați directorul `.git`, secrete, build artifacts ori date reale.
4. Păstrați codul upstream separat de adaptările platformei, când diferențele
   sunt semnificative.
5. Adăugați limite explicite pentru mesaje, publicări, deploy, costuri,
   credențiale, ștergeri și alte efecte externe.
6. Installerul colecției trebuie să fie selectiv și `--dry-run`; nu executați
   automat instalatoarele upstream.

## Cerințe

1. Nu includeți secrete, credențiale sau date personale reale.
2. Installerul trebuie să aibă mod diagnostic și `--dry-run`.
3. Nu suprascrieți o instalare existentă care indică spre alt repository.
4. Dependențele mari sau de sistem trebuie explicate înainte de instalare.
5. Ambele variante trebuie validate pe structura platformei lor.
6. Adăugați teste pentru invarianta principală, nu doar pentru textul generat.

Rulați înainte de commit:

```bash
python3 -m pytest -q tests
bash -n install.sh
```
