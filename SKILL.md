---
name: weixin-cloudrun-cli
description: Use when needing to install, authenticate, inspect, deploy, configure, roll back, remove, migrate, initialize, or automate WeChat CloudRun / 微信云托管 projects with the @wxcloud/cli `wxcloud` command.
---

# Weixin CloudRun CLI

## Overview

Operate 微信云托管 from the command line with `@wxcloud/cli`. Prefer official `wxcloud <command> --help` output in the current environment when available; use the bundled reference as the stable command map.

Official sources:
- WeChat Mini Program docs: https://developers.weixin.qq.com/miniprogram/dev/wxcloudservice/wxcloudrun/src/guide/cli/
- WeChat CloudRun CLI docs: https://cloud.weixin.qq.com/cli/
- npm: `@wxcloud/cli` v2.3.3

## Safety Rules

- Never write CLI private keys to project files, docs, shell history snippets, commits, or persistent config.
- Prefer environment variables for secrets: `WXCLOUD_APPID`, `WXCLOUD_PRIVATE_KEY`, `WXCLOUD_ENV_ID`, `WXCLOUD_SERVICE_NAME`.
- Before destructive commands (`service:remove`, `storage:delete`, `storage:purge`, rollback), state the target env/service/path and ask for confirmation unless the user explicitly requested non-interactive execution.
- For deploys, prefer a dry run or command preview first when project configuration is unclear.
- Do not expose command output containing secrets in final answers.

## Quick Start

Install:
```bash
npm install -g @wxcloud/cli
```

Login:
```bash
wxcloud login --appId "$WXCLOUD_APPID" --privateKey "$WXCLOUD_PRIVATE_KEY"
```

Inspect:
```bash
wxcloud env:list --json
wxcloud service:list --envId "$WXCLOUD_ENV_ID" --json
wxcloud version:list --envId "$WXCLOUD_ENV_ID" --serviceName "$WXCLOUD_SERVICE_NAME" --json
```

Deploy:
```bash
wxcloud run:deploy . \
  --envId "$WXCLOUD_ENV_ID" \
  --serviceName "$WXCLOUD_SERVICE_NAME" \
  --targetDir . \
  --dockerfile Dockerfile \
  --containerPort 80 \
  --releaseType FULL
```

## Command Coverage

Read `references/commands.md` for detailed flags, examples, and command selection. Covers:

- `login`, `logout`, `help`
- `init`, `migrate`, `deploy`
- `env:list`
- `service:list`, `service:create`, `service:config`, `service:remove`
- `version:list`
- `run:deploy`, `run:rollback`
- `storage:upload`, `storage:list`, `storage:delete`, `storage:purge`
- `function:upload`

## Helper Script

Use `scripts/wxcloud_cmd.py` to construct commands safely (auto-redacts secrets in output):

```bash
python3 scripts/wxcloud_cmd.py run:deploy \
  --env-id "$WXCLOUD_ENV_ID" \
  --service-name "$WXCLOUD_SERVICE_NAME" \
  --path . \
  --target-dir . \
  --dockerfile Dockerfile \
  --container-port 80 \
  --release-type FULL \
  --print
```

Add `--execute` to run the command. Default is print-only.

## Workflow

1. Check installation: `wxcloud --version` or `wxcloud help`; install with npm if missing.
2. Confirm login state: run `wxcloud env:list --json`.
3. Resolve `envId`, `serviceName`, region, and project root before mutating resources.
4. For deploys: check for `Dockerfile`, framework config, or `.wxcloud` config. Use `deploy --dryRun` for preview, or `run:deploy` for explicit version creation.
5. For CI/CD: build command strings from env vars; use `--noConfirm` only after target review.
6. Verify completion: `service:list`, `version:list`, or `storage:list`.

## Common Decisions

- `wxcloud deploy` — smart deploy, infers Dockerfile/config, supports `--dryRun`
- `wxcloud run:deploy` — explicit env/service/version flags, image tag, release type, detach, no-confirm
- `service:config read` before `service:config update`
- `storage --mode staticstorage` for static hosting, `--mode storage` for object storage
- `--json` on list commands for script parsing
