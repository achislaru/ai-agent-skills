---
name: aws-cli
description: Use when AWS resources must be inspected or managed through the aws CLI. Do not use for other clouds, Terraform authoring, or when the user requested the AWS console, SDK, or connector.
---

# AWS CLI

## Distribution Guardrails

- Confirm the authenticated identity and target scope (account, project, region, workspace, or environment) before any mutation.
- Start with read-only inspection. If the current request does not already authorize the exact target and action, show the planned command before writes, deploys, deletes, purchases, messages, calls, or public exposure.
- Installing the external CLI is a separate action. Do not run bootstrap/install-tool.sh unless the user asks for installation and approves any package-manager or system changes.
- Keep credentials out of prompts, command arguments, logs, shell history, and commits. Never print tokens or secret values.
- Do not run commands that reveal or mint credentials in agent-visible output. Have the user create or retrieve secrets in a trusted terminal or provider console and store them directly in a secret manager.
- Browser/device login and reused browser profiles are credentialed access. Confirm the signed-in account and tenant before relying on them.
- Preserve the user's requested tool choice; do not replace a requested connector, MCP server, or API with this CLI without agreement.

Command-line interface for supported Amazon Web Services resources and account contexts.

- **Official repo:** https://github.com/aws/aws-cli
- **Docs:** https://docs.aws.amazon.com/cli/

## Authentication

```bash
aws configure                        # Credentialed interactive setup; run in a trusted user terminal
aws configure --profile staging      # Configure named profile
aws sts get-caller-identity          # Verify current identity
aws sso login --profile my-sso       # Credentialed browser/device login
```

Environment variables: `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `AWS_DEFAULT_REGION`

## Common Commands

### S3
```bash
aws s3 ls                                    # List buckets
aws s3 ls s3://my-bucket/                    # List objects
aws s3 cp file.txt s3://my-bucket/           # Upload file
aws s3 cp s3://my-bucket/file.txt ./         # Download file
aws s3 sync ./dist s3://my-bucket/ --delete  # Sync directory
aws s3 rm s3://my-bucket/file.txt            # Delete object
aws s3 mb s3://new-bucket                    # Create bucket
```

### Lambda
```bash
aws lambda list-functions --query 'Functions[].FunctionName'
aws lambda invoke --function-name my-func --payload '{}' output.json
aws lambda update-function-code --function-name my-func --zip-file fileb://deploy.zip
aws lambda get-function --function-name my-func
aws logs tail /aws/lambda/my-func --follow   # Tail CloudWatch logs
```

### EC2
```bash
aws ec2 describe-instances --query 'Reservations[].Instances[].[InstanceId,State.Name,PublicIpAddress]' --output table
aws ec2 start-instances --instance-ids i-xxx
aws ec2 stop-instances --instance-ids i-xxx
```

### IAM
```bash
aws iam list-users
aws iam list-roles --query 'Roles[].RoleName'
aws iam get-role --role-name my-role
```

### DynamoDB
```bash
aws dynamodb list-tables
aws dynamodb scan --table-name my-table --max-items 10
aws dynamodb put-item --table-name my-table --item '{"id":{"S":"123"}}'
aws dynamodb query --table-name my-table --key-condition-expression "id = :v" --expression-attribute-values '{":v":{"S":"123"}}'
```

### CloudFormation
```bash
aws cloudformation list-stacks --stack-status-filter CREATE_COMPLETE
aws cloudformation describe-stacks --stack-name my-stack
```

## Agent Best Practices

- Always use `--output json` with `--query` (JMESPath) for structured output
- Use `--dry-run` flag where available before destructive operations
- Use `--profile` to target specific accounts
- Use `aws sts get-caller-identity` to confirm which account you're operating on
- Prefer `aws s3` (high-level) over `aws s3api` (low-level) for common operations
- Use `--no-paginate` or `--max-items` to control output size

## Example Workflows

### Deploy static site to S3
```bash
aws s3 sync ./build s3://my-site-bucket/ --delete
aws cloudfront create-invalidation --distribution-id E1234 --paths "/*"
```

### Check Lambda function status
```bash
aws lambda get-function --function-name my-func --query 'Configuration.{State:State,Runtime:Runtime,Memory:MemorySize}' --output table
```
