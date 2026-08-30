# Proveniență CLI Agent Tools

Acest director păstrează metadatele repository-ului upstream
`grandamenium/cli-agent-tools` la commitul înregistrat în manifest.

Cele 31 de directoare `tools/*` au devenit skill-uri independente în
`skills/<name>-cli/`. Fiecare păstrează propriul `SKILL.md`, iar scriptul care
instalează utilitarul extern a fost mutat explicit în
`bootstrap/install-tool.sh` ca să nu fie confundat cu installerul skill-ului.

- [UPSTREAM_README.md](UPSTREAM_README.md) — README-ul original;
- [registry.json](registry.json) — registrul original;
- [install-all.sh.txt](install-all.sh.txt) — installerul original păstrat ca
  artefact neexecutabil; căile sale `tools/*` nu mai reprezintă structura
  publicată.

Instalați skill-urile prin `install-skill.sh`. Inspectați și autorizați separat
orice instalare de Homebrew, npm, pip, apt sau alt manager de sistem.
