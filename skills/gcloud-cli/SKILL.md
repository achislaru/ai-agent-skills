---
name: gcloud-cli
description: Use when Google Cloud projects or resources must be inspected or managed through gcloud. Do not use for Firebase-only workflows, other clouds, or when the user requested the console, SDK, or connector.
---

# Google Cloud CLI (gcloud)

## Distribution Guardrails

- Confirm the authenticated identity and target scope (account, project, region, workspace, or environment) before any mutation.
- Start with read-only inspection. If the current request does not already authorize the exact target and action, show the planned command before writes, deploys, deletes, purchases, messages, calls, or public exposure.
- Installing the external CLI is a separate action. Do not run bootstrap/install-tool.sh unless the user asks for installation and approves any package-manager or system changes.
- Keep credentials out of prompts, command arguments, logs, shell history, and commits. Never print tokens or secret values.
- Do not run commands that reveal or mint credentials in agent-visible output. Have the user create or retrieve secrets in a trusted terminal or provider console and store them directly in a secret manager.
- Browser/device login and reused browser profiles are credentialed access. Confirm the signed-in account and tenant before relying on them.
- Preserve the user's requested tool choice; do not replace a requested connector, MCP server, or API with this CLI without agreement.

Command-line interface for supported Google Cloud resources, projects, and account contexts.

- **Official repo:** https://github.com/google-cloud-sdk/google-cloud-sdk
- **Docs:** https://cloud.google.com/sdk/docs

## Authentication

```bash
gcloud auth login                      # Credentialed browser login
gcloud auth application-default login  # Credentialed ADC setup for libraries
gcloud auth list                       # List authenticated accounts
gcloud config set project PROJECT_ID   # Set active project
gcloud config list                     # Show current config
```

## Common Commands

### Projects
```bash
gcloud projects list
gcloud projects describe PROJECT_ID
gcloud config set project PROJECT_ID
```

### Compute Engine
```bash
gcloud compute instances list
gcloud compute instances create my-vm --machine-type=e2-medium --zone=us-central1-a
gcloud compute instances start my-vm --zone=us-central1-a
gcloud compute instances stop my-vm --zone=us-central1-a
gcloud compute ssh my-vm --zone=us-central1-a
```

### Cloud Run
```bash
gcloud run deploy my-service --source . --region us-central1
gcloud run services list
gcloud run services describe my-service --region us-central1
gcloud run services logs read my-service --region us-central1
```

### Cloud Functions
```bash
gcloud functions deploy my-func --runtime nodejs20 --trigger-http --entry-point handler
gcloud functions list
gcloud functions logs read my-func
gcloud functions call my-func --data '{"key":"value"}'
```

### Cloud Storage
```bash
gcloud storage ls
gcloud storage cp file.txt gs://my-bucket/
gcloud storage cp gs://my-bucket/file.txt ./
gcloud storage rm gs://my-bucket/file.txt
```

### BigQuery
```bash
bq ls                                    # List datasets
bq query --use_legacy_sql=false 'SELECT * FROM dataset.table LIMIT 10'
bq show dataset.table
```

## Agent Best Practices

- Use `--format=json` for machine-readable output
- Use `--quiet` to suppress interactive prompts
- Always check `gcloud config list` to confirm active project
- Use `--project=PROJECT_ID` flag to target specific projects without switching context
- Use `gcloud services enable SERVICE` to enable APIs before using them
- Filter with `--filter` flag: `gcloud compute instances list --filter="status=RUNNING"`

## Example Workflows

### Deploy to Cloud Run
```bash
gcloud run deploy my-app --source . --region us-central1 --allow-unauthenticated --quiet
```

### Get all running VMs
```bash
gcloud compute instances list --filter="status=RUNNING" --format="json" | jq '.[].name'
```
