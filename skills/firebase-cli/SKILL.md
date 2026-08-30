---
name: firebase-cli
description: Use when a Firebase project must be inspected, emulated, configured, or deployed through firebase. Do not use for general Google Cloud administration or when the user requested the console, SDK, or connector.
---

# Firebase CLI

## Distribution Guardrails

- Confirm the authenticated identity and target scope (account, project, region, workspace, or environment) before any mutation.
- Start with read-only inspection. If the current request does not already authorize the exact target and action, show the planned command before writes, deploys, deletes, purchases, messages, calls, or public exposure.
- Installing the external CLI is a separate action. Do not run bootstrap/install-tool.sh unless the user asks for installation and approves any package-manager or system changes.
- Keep credentials out of prompts, command arguments, logs, shell history, and commits. Never print tokens or secret values.
- Do not run commands that reveal or mint credentials in agent-visible output. Have the user create or retrieve secrets in a trusted terminal or provider console and store them directly in a secret manager.
- Browser/device login and reused browser profiles are credentialed access. Confirm the signed-in account and tenant before relying on them.
- Preserve the user's requested tool choice; do not replace a requested connector, MCP server, or API with this CLI without agreement.

Official CLI for Firebase. Manage hosting, functions, Firestore, auth, and storage.

- **Official repo:** https://github.com/firebase/firebase-tools
- **Docs:** https://firebase.google.com/docs/cli

## Authentication

```bash
firebase login                            # Credentialed browser login
firebase login --no-localhost             # Credentialed remote/device flow
firebase projects:list                    # List available projects
firebase use PROJECT_ID                   # Select active project
```

## Common Commands

### Project Setup
```bash
firebase init                             # Interactive project setup
firebase init hosting functions firestore # Init specific features
firebase projects:list
firebase use --add                        # Add project alias
```

### Hosting
```bash
firebase deploy --only hosting            # Deploy hosting
firebase hosting:channel:deploy preview   # Preview channel
firebase hosting:channel:list
firebase hosting:disable                  # Take site offline
```

### Cloud Functions
```bash
firebase deploy --only functions                    # Deploy all functions
firebase deploy --only functions:myFunction         # Deploy specific function
firebase functions:log                              # View function logs
firebase functions:shell                            # Interactive function testing
firebase emulators:start --only functions           # Local emulator
```

### Firestore
```bash
firebase firestore:indexes                          # List indexes
firebase firestore:delete --all-collections         # Delete all data (careful!)
firebase emulators:start --only firestore           # Local emulator
```

### Emulators
```bash
firebase emulators:start                            # Start all emulators
firebase emulators:start --only auth,firestore      # Specific emulators
firebase emulators:export ./backup                  # Export emulator data
firebase emulators:start --import=./backup          # Import on start
```

### Extensions
```bash
firebase ext:install firebase/firestore-send-email
firebase ext:list
```

## Agent Best Practices

- Use `firebase emulators:start` for local development and testing
- Deploy specific features with `--only` to avoid unintended changes
- Use `firebase deploy --only hosting` for frontend-only deploys
- Check `firebase use` to confirm active project before deploying
- Use preview channels for testing: `firebase hosting:channel:deploy staging`
- Export/import emulator data to preserve test state

## Example Workflows

### Deploy full project
```bash
firebase deploy
```

### Start local dev environment
```bash
firebase emulators:start --import=./emulator-data --export-on-exit=./emulator-data
```
