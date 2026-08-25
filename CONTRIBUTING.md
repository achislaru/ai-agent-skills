# Contribuții

Un skill nou se adaugă sub `skills/<nume>/` și trebuie să conțină:

```text
core/          implementarea comună, dacă există
bootstrap/     doctor și installer pentru dependențe
claude-code/   distribuția Claude Code
codex/         distribuția Codex
README.md      scop, instalare, limite și exemple
```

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
