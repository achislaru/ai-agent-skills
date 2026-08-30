---
name: httpie-cli
description: Use when an HTTP request must be constructed, previewed, or debugged with HTTPie. Do not use for browser automation, load testing, or authenticated requests whose credentials cannot stay outside agent-visible arguments.
---

# HTTPie

## Distribution Guardrails

- Confirm the authenticated identity and target scope (account, project, region, workspace, or environment) before any mutation.
- Start with read-only inspection. If the current request does not already authorize the exact target and action, show the planned command before writes, deploys, deletes, purchases, messages, calls, or public exposure.
- Installing the external CLI is a separate action. Do not run bootstrap/install-tool.sh unless the user asks for installation and approves any package-manager or system changes.
- Keep credentials out of prompts, command arguments, logs, shell history, and commits. Never print tokens or secret values.
- Do not run commands that reveal or mint credentials in agent-visible output. Have the user create or retrieve secrets in a trusted terminal or provider console and store them directly in a secret manager.
- Browser/device login and reused browser profiles are credentialed access. Confirm the signed-in account and tenant before relying on them.
- Preserve the user's requested tool choice; do not replace a requested connector, MCP server, or API with this CLI without agreement.

Terminal HTTP client with JSON handling, request sessions, and formatted responses.

- **Official repo:** https://github.com/httpie/cli
- **Docs:** https://httpie.io/docs/cli

## Common Commands

### GET Requests
```bash
http GET https://api.example.com/users
https api.example.com/users                  # https shorthand
http api.example.com/users                   # http shorthand
http api.example.com/users?page=2            # Query params
http api.example.com/users page==2 limit==10 # Query params (cleaner)
```

### POST Requests
```bash
http POST api.example.com/users name=John email=john@test.com   # JSON body
http POST api.example.com/users name=John age:=30               # := for non-string
http POST api.example.com/users tags:='["a","b"]'               # := for arrays/objects
http --form POST api.example.com/upload file@./photo.jpg        # Form data / file upload
```

### PUT / PATCH / DELETE
```bash
http PUT api.example.com/users/1 name=Jane
http PATCH api.example.com/users/1 status=active
http DELETE api.example.com/users/1
```

### Headers
```bash
http api.example.com/users X-Custom-Header:value
```

For authenticated requests, have the user create a protected HTTPie session in
a trusted terminal or use a credential helper supported by the installed
version. Do not put passwords, bearer tokens, or API keys in command arguments.

### Output Control
```bash
http api.example.com/users --print=b         # Body only
http api.example.com/users --print=h         # Headers only
http api.example.com/users --print=hb        # Headers + body
http -b api.example.com/users                # Body only shorthand
http -h api.example.com/users                # Headers only shorthand
http --json api.example.com/users            # Force JSON
http --download api.example.com/file.zip     # Download file
```

### Sessions
```bash
http --session=mysession api.example.com/protected   # Uses credentialed stored cookies/auth
```

Treat the session file as a credential: do not print, commit, or copy it, and
confirm which account it represents before sending a request.

## Agent Best Practices

- Use `-b` (body only) for clean output when piping to jq
- Use `--print=b` for scripts, default output includes headers
- Use `:=` for non-string JSON values (numbers, booleans, arrays)
- Use an existing protected `--session` only after confirming its account and scope
- Use `--check-status` to exit with error on 4xx/5xx responses
- Pipe to jq for further processing: `http -b api.example.com/users | jq '.data'`
- Use `--offline` to preview requests without sending them

## Example Workflows

### Test an API endpoint
```bash
http -b GET api.example.com/health | jq '.status'
```

### Create a resource with JSON body
```bash
http POST api.example.com/posts \
  title="My Post" \
  body="Content here" \
  published:=true \
  tags:='["dev","cli"]'
```
