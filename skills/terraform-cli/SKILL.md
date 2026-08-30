---
name: terraform-cli
description: Use when Terraform configuration must be initialized, validated, planned, inspected, or explicitly applied. Do not use for ad hoc provider CLI work or run apply and destroy without an approved workspace and plan.
---

# Terraform CLI

## Distribution Guardrails

- Confirm the authenticated identity and target scope (account, project, region, workspace, or environment) before any mutation.
- Start with read-only inspection. If the current request does not already authorize the exact target and action, show the planned command before writes, deploys, deletes, purchases, messages, calls, or public exposure.
- Installing the external CLI is a separate action. Do not run bootstrap/install-tool.sh unless the user asks for installation and approves any package-manager or system changes.
- Keep credentials out of prompts, command arguments, logs, shell history, and commits. Never print tokens or secret values.
- Do not run commands that reveal or mint credentials in agent-visible output. Have the user create or retrieve secrets in a trusted terminal or provider console and store them directly in a secret manager.
- Browser/device login and reused browser profiles are credentialed access. Confirm the signed-in account and tenant before relying on them.
- Preserve the user's requested tool choice; do not replace a requested connector, MCP server, or API with this CLI without agreement.

Infrastructure as code tool. Define cloud resources in HCL, plan changes, and apply them safely.

- **Official repo:** https://github.com/hashicorp/terraform
- **Docs:** https://developer.hashicorp.com/terraform/cli

## Core Workflow

```bash
terraform init        # Initialize working directory, download providers
terraform plan        # Preview changes
terraform apply       # Apply changes (with confirmation)
terraform apply -auto-approve  # Apply without confirmation
terraform destroy     # Destroy all managed resources
```

## Common Commands

### State Management
```bash
terraform state list                      # List all resources in state
terraform state show aws_instance.my_vm   # Show resource details
terraform state mv old_name new_name      # Rename resource
terraform state rm resource_name          # Remove from state (not destroyed)
terraform state pull                      # Download remote state
```

### Planning
```bash
terraform plan -out=plan.tfplan           # Save plan to file
terraform apply plan.tfplan               # Apply saved plan
terraform plan -target=aws_instance.my_vm # Plan specific resource
terraform plan -var="region=us-west-2"    # Pass variable
terraform plan -var-file=prod.tfvars      # Use variable file
```

### Workspace Management
```bash
terraform workspace list
terraform workspace new staging
terraform workspace select production
terraform workspace show
```

### Output and Formatting
```bash
terraform output                          # Show all outputs
terraform output -json                    # JSON format
terraform output db_endpoint              # Specific output
terraform fmt                             # Format HCL files
terraform validate                        # Validate configuration
```

### Import
```bash
terraform import aws_instance.my_vm i-1234567890abcdef0
```

## Agent Best Practices

- Always run `terraform plan` before `terraform apply` to preview changes
- Use `-out=plan.tfplan` to save plans and apply them exactly
- Use `-target` flag sparingly - only for debugging specific resources
- Use `terraform output -json` for machine-readable output
- Run `terraform fmt` before committing to keep consistent formatting
- Use `terraform validate` to check syntax without accessing providers
- Never store state files in git - use remote backends (S3, GCS, Terraform Cloud)
- Use `-auto-approve` only in automated pipelines, not for manual runs

## Example Workflows

### Initialize and deploy
```bash
terraform init
terraform plan -out=deploy.tfplan
terraform apply deploy.tfplan
```

### Check current infrastructure
```bash
terraform state list
terraform output -json | jq
```
