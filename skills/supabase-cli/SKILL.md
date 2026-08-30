---
name: supabase-cli
description: Use when a Supabase project needs local services, migrations, schema inspection, functions, or deployment through supabase. Do not use for unrelated PostgreSQL administration or when the user requested the dashboard or connector.
---

# Supabase CLI

## Distribution Guardrails

- Confirm the authenticated identity and target scope (account, project, region, workspace, or environment) before any mutation.
- Start with read-only inspection. If the current request does not already authorize the exact target and action, show the planned command before writes, deploys, deletes, purchases, messages, calls, or public exposure.
- Installing the external CLI is a separate action. Do not run bootstrap/install-tool.sh unless the user asks for installation and approves any package-manager or system changes.
- Keep credentials out of prompts, command arguments, logs, shell history, and commits. Never print tokens or secret values.
- Do not run commands that reveal or mint credentials in agent-visible output. Have the user create or retrieve secrets in a trusted terminal or provider console and store them directly in a secret manager.
- Browser/device login and reused browser profiles are credentialed access. Confirm the signed-in account and tenant before relying on them.
- Preserve the user's requested tool choice; do not replace a requested connector, MCP server, or API with this CLI without agreement.

Official CLI for Supabase. Manage PostgreSQL databases, auth, storage, edge functions, and local development.

- **Official repo:** https://github.com/supabase/cli
- **Docs:** https://supabase.com/docs/reference/cli

## Authentication

```bash
supabase login                            # Credentialed browser login
supabase link --project-ref PROJECT_REF   # Link to remote project
```

## Common Commands

### Local Development
```bash
supabase init                             # Initialize new project
supabase start                            # Start local Supabase stack
supabase stop                             # Stop local stack
supabase db reset                         # Reset local database
```

`supabase status` can print local key material. Run it only in a trusted user
terminal, and do not paste its key-bearing output into the agent transcript.

### Database & Migrations
```bash
supabase migration new create_users       # Create new migration
supabase migration list                   # List migrations
supabase db push                          # Push migrations to remote
supabase db pull                          # Pull remote schema as migration
supabase db diff --schema public          # Diff local vs remote
supabase db dump --data-only -f seed.sql  # Dump data
```

### Edge Functions
```bash
supabase functions new my-function        # Create new function
supabase functions serve my-function      # Serve locally
supabase functions deploy my-function     # Deploy to production
supabase functions list                   # List deployed functions
supabase functions delete my-function     # Delete function
```

### Type Generation
```bash
supabase gen types typescript --local > types/supabase.ts
supabase gen types typescript --linked > types/supabase.ts
```

### Secrets
```bash
supabase secrets list
supabase secrets unset MY_SECRET
# Set secret values only in a trusted user terminal using a supported non-argv input path.
```

## Agent Best Practices

- Treat local status output as credential-bearing because it can include service keys
- Always create migrations for schema changes instead of modifying directly
- Use `supabase db diff` to check for drift between local and remote
- Use `supabase gen types` after schema changes to keep types in sync
- Run `supabase db reset` to test migrations from scratch
- Use `supabase functions serve` with `--env-file` for local secrets

## Example Workflows

### Create and apply a migration
```bash
supabase migration new add_profiles_table
# Edit the migration file in supabase/migrations/
supabase db reset  # Test locally
supabase db push   # Deploy to remote
```

### Generate TypeScript types
```bash
supabase gen types typescript --linked > src/types/database.ts
```
