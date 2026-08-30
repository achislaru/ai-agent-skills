---
name: docker-cli
description: Use when local Docker image, container, network, volume, or Compose operations are required. Do not use for Kubernetes orchestration or mutate a remote container platform unless that target is explicit.
---

# Docker CLI

## Distribution Guardrails

- Confirm the authenticated identity and target scope (account, project, region, workspace, or environment) before any mutation.
- Start with read-only inspection. If the current request does not already authorize the exact target and action, show the planned command before writes, deploys, deletes, purchases, messages, calls, or public exposure.
- Installing the external CLI is a separate action. Do not run bootstrap/install-tool.sh unless the user asks for installation and approves any package-manager or system changes.
- Keep credentials out of prompts, command arguments, logs, shell history, and commits. Never print tokens or secret values.
- Do not run commands that reveal or mint credentials in agent-visible output. Have the user create or retrieve secrets in a trusted terminal or provider console and store them directly in a secret manager.
- Browser/device login and reused browser profiles are credentialed access. Confirm the signed-in account and tenant before relying on them.
- Preserve the user's requested tool choice; do not replace a requested connector, MCP server, or API with this CLI without agreement.

Container runtime and management tool. Build images, run containers, manage networks, volumes, and orchestrate with Compose.

- **Official repo:** https://github.com/docker/cli
- **Docs:** https://docs.docker.com/reference/cli/docker/

## Common Commands

### Images
```bash
docker build -t my-app:latest .
docker build -t my-app:latest -f Dockerfile.prod .
docker images
docker image prune -f                    # Remove dangling images
docker pull nginx:latest
docker push registry.example.com/my-app:latest
docker tag my-app:latest registry.example.com/my-app:v1
```

### Containers
```bash
docker run -d --name my-app -p 3000:3000 my-app:latest
docker run -it --rm ubuntu:latest bash    # Interactive, auto-remove
docker run -d -v $(pwd):/app -w /app node:20 npm start
docker ps                                 # Running containers
docker ps -a                              # All containers
docker logs my-app --follow --tail 50
docker exec -it my-app bash               # Shell into container
docker stop my-app
docker rm my-app
docker inspect my-app
```

### Docker Compose
```bash
docker compose up -d                      # Start all services
docker compose up -d --build              # Rebuild and start
docker compose down                       # Stop and remove
docker compose logs -f service-name       # Follow service logs
docker compose ps                         # List services
docker compose exec service-name bash     # Shell into service
docker compose pull                       # Pull latest images
```

### Volumes and Networks
```bash
docker volume ls
docker volume create my-data
docker network ls
docker network create my-network
```

### System
```bash
docker system df                          # Disk usage
docker system prune -f                    # Clean up everything unused
docker stats                              # Live resource usage
```

## Agent Best Practices

- Use `-d` (detach) for background containers, `--rm` for temporary ones
- Use `docker compose` over individual `docker run` for multi-service apps
- Always tag images with specific versions, not just `latest`
- Use `docker logs --tail 50` to limit log output
- Use `docker inspect --format '{{.State.Status}}'` for specific fields
- Use `docker compose --profile test up` for conditional services
- Pipe `docker ps --format json` for structured output

## Example Workflows

### Build and run a dev container
```bash
docker build -t my-app:dev .
docker run -d --name my-app -p 3000:3000 -v $(pwd)/src:/app/src my-app:dev
docker logs my-app --follow
```

### Clean up all stopped containers and unused images
```bash
docker system prune -af --volumes
```
