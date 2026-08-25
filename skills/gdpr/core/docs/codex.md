# Using sensitive-data-guard with Codex

Codex can orchestrate local commands, but the model itself is cloud-hosted.
Therefore a terminal command is safe only when it does not echo raw or restored
personal data into the tool transcript. `sdg` provides metadata-only and
private-file modes for this boundary.

## 1. Install and restart Codex

```bash
git clone https://github.com/achislaru/sensitive-data-guard.git
cd sensitive-data-guard
./install.sh
```

The installer creates a repository-local virtual environment, exposes `sdg` in
`~/.local/bin`, and registers the repository as
`~/.codex/skills/sensitive-data-guard`. Restart Codex after the first install so
the skill catalog is refreshed.

The installation downloads the Romanian spaCy model and certifies the machine.
For Moldova and Romania together:

```bash
SDG_LOCALES="ro_RO md_MD" ./install.sh
```

Certification requires disk encryption, a loopback-only Ollama service, and a
capable local model for the `local` path. Re-run `sdg certify` every 30 days and
after hardware, model, or package-version changes.

For a dependency-only CI/offline install, set both `SDG_NO_MODEL=1` and
`SDG_NO_CERTIFY=1`. That mode deliberately creates no usable PII path.

## 2. Give Codex a path, not data

Good request:

> Folosește `$sensitive-data-guard` pentru fișierul local
> `/Users/me/private/payroll.csv` și salvează raportul în
> `/Users/me/private/report.txt`.

Do not paste real records into the prompt. Do not ask Codex to preview the
source file. A file uploaded directly to a cloud conversation has already
crossed the local-only boundary before the skill can act.

## 3. Preflight and channel gate

Codex runs `sdg preflight` before reading the file. If the source came through
Telegram, Slack, or another remote transport, it also runs `sdg ingest-scan`.
Exit code `2` always stops the workflow. A quarantined file is not opened.

## 4. Choose the processing route

- `ai_local`: Codex runs `sdg protocol local-run`. The raw prompt travels only
  to Ollama on `127.0.0.1`; the final result is stored locally with mode `0600`.
- `ai_cloud`: `sdg protocol run` emits only a re-scanned pseudonymized prompt.
  Codex processes that prompt, then `sdg protocol resume --out ...` restores
  values locally without printing them.
- No matching protocol: create, validate, and import a protocol first. Do not
  downgrade a local-only classification to a cloud path.

## 5. Receive the result

Codex reports the output path and safe metadata, not the protected content.
Open the result with a trusted local application. Do not ask Codex to summarize
the restored file afterward; that would place it back into the cloud context.

## 6. Failures and incidents

- `sdg` missing: reinstall or make `~/.local/bin` available in `PATH`.
- Invalid/expired passport: run `sdg certify` and address the reported probe.
- Required path not enabled: do not substitute another route.
- Residual PII / exit `2`: treat as a hard stop and inspect locally.
- Remote special-category file quarantined: keep it local and follow the
  organization's incident/DPIA process; the tool does not auto-notify a DPA.

The Claude Code `UserPromptSubmit` hook in `hooks/` is not installed into Codex:
Codex has no equivalent repository hook contract here. In Codex, the skill's
mandatory first-step instructions provide the channel gate.
