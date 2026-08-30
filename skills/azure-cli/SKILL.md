---
name: azure-cli
description: Use when Microsoft Azure resources must be inspected or managed through az. Do not use for other clouds, Terraform authoring, or when the user requested the Azure portal, SDK, or connector.
---

# Azure CLI (az)

## Distribution Guardrails

- Confirm the authenticated identity and target scope (account, project, region, workspace, or environment) before any mutation.
- Start with read-only inspection. If the current request does not already authorize the exact target and action, show the planned command before writes, deploys, deletes, purchases, messages, calls, or public exposure.
- Installing the external CLI is a separate action. Do not run bootstrap/install-tool.sh unless the user asks for installation and approves any package-manager or system changes.
- Keep credentials out of prompts, command arguments, logs, shell history, and commits. Never print tokens or secret values.
- Do not run commands that reveal or mint credentials in agent-visible output. Have the user create or retrieve secrets in a trusted terminal or provider console and store them directly in a secret manager.
- Browser/device login and reused browser profiles are credentialed access. Confirm the signed-in account and tenant before relying on them.
- Preserve the user's requested tool choice; do not replace a requested connector, MCP server, or API with this CLI without agreement.

Command-line interface for supported Microsoft Azure resources and subscriptions.

- **Official repo:** https://github.com/Azure/azure-cli
- **Docs:** https://learn.microsoft.com/en-us/cli/azure/

## Authentication

```bash
az login                    # Credentialed browser login
az login --use-device-code  # Credentialed device-code flow
az account show             # Show current subscription
az account list --output table
az account set --subscription SUB_ID
```

## Common Commands

### Resource Groups
```bash
az group list --output table
az group create --name my-rg --location eastus
az group delete --name my-rg --yes
```

### App Service
```bash
az webapp list --output table
az webapp create --resource-group my-rg --plan my-plan --name my-app --runtime "NODE:20-lts"
az webapp deploy --resource-group my-rg --name my-app --src-path ./app.zip
az webapp log tail --resource-group my-rg --name my-app
az webapp config appsettings set --resource-group my-rg --name my-app --settings LOG_LEVEL=info
```

### Functions
```bash
az functionapp list --output table
az functionapp create --resource-group my-rg --consumption-plan-location eastus --runtime node --name my-func --storage-account mystorage
func azure functionapp publish my-func
```

### Virtual Machines
```bash
az vm list --output table
az vm create --resource-group my-rg --name my-vm --image Ubuntu2204 --admin-username azureuser --generate-ssh-keys
az vm start --resource-group my-rg --name my-vm
az vm stop --resource-group my-rg --name my-vm
```

### Storage
```bash
az storage account list --output table
az storage blob upload --account-name mystorage --container-name mycontainer --file ./data.txt --name data.txt
az storage blob list --account-name mystorage --container-name mycontainer --output table
```

## Agent Best Practices

- Use `--output json` with `--query` (JMESPath) for structured output
- Use `--no-wait` for long-running operations to avoid blocking
- Always check `az account show` to confirm active subscription
- Use `--yes` flag to skip confirmation prompts in automation
- Use `az find "keyword"` to discover commands
- Use `az interactive` for command exploration (human use)

## Example Workflows

### Deploy a web app
```bash
az webapp up --resource-group my-rg --name my-app --runtime "NODE:20-lts" --sku F1
```

### List all resources in a resource group
```bash
az resource list --resource-group my-rg --output json --query '[].{name:name, type:type}'
```
