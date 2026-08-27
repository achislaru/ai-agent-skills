# AI Agent Skills

Repository public pentru skill-uri reutilizabile, cu distribuții separate pentru
Claude Code și Codex.

## Catalog

| Skill | Claude Code | Codex | Stare |
| --- | --- | --- | --- |
| [GDPR / Sensitive Data Guard](skills/gdpr/README.md) | Da | Da | Beta |
| [M2C1 / Agentic Coding Loop](skills/m2c1/README.md) | Da | Da | Adaptare publică |
| [Agent Architects Community Pack](skills/agent-architects/README.md) | 10 + 2 colecții | One Big Feature | 13 importuri auditate |

## Instalare rapidă

Clonează repository-ul și alege platforma:

```bash
git clone https://github.com/achislaru/ai-agent-skills.git
cd ai-agent-skills

./install.sh --platform codex
# sau
./install.sh --platform claude-code
# sau ambele
./install.sh --platform both
```

Installerul verifică stack-ul înainte de instalare și repară automat ce poate:
Python 3.11+, mediul virtual, pachetele Python, modelul spaCy, Ollama, modelul
local și înregistrarea skill-ului. Instalările de sistem și descărcările mari
cer confirmare; `--yes` confirmă toate etapele.

```bash
./install.sh --platform both --yes
```

M2C1 are un installer separat, fără dependențe de sistem:

```bash
./skills/m2c1/install.sh --platform codex
# sau: claude-code / both
```

Colecția Agent Architects se instalează selectiv:

```bash
./skills/agent-architects/install.sh --list
./skills/agent-architects/install.sh --skill one-big-feature --platform codex
```

## Principii

- Fiecare skill are un nucleu comun și adaptoare separate pentru fiecare agent.
- Un diagnostic nu modifică sistemul; instalarea este o comandă separată.
- Nicio variantă nu reduce regulile de siguranță ca să funcționeze pe un sistem
  incomplet.
- Datele de test sunt sintetice; repository-ul nu conține PII real.

## Structură

```text
skills/
  gdpr/
    core/          motorul și testele comune
    bootstrap/     verificare și instalare
    claude-code/   SKILL.md și hook Claude Code
    codex/         SKILL.md și metadata Codex
  m2c1/
    claude-code/   protocolul upstream și șabloanele sale
    codex/         adaptarea nativă pentru Codex
  agent-architects/
    upstream/      snapshot-uri MIT auditate
    codex/         adaptări Codex native
```

Consultați [CONTRIBUTING.md](CONTRIBUTING.md) înainte de a adăuga un skill nou.
Problemele de confidențialitate se raportează conform [SECURITY.md](SECURITY.md),
fără a include date personale reale într-un issue public.

## Licență

MIT — vezi [LICENSE](LICENSE).
