# Weixin CloudRun CLI Command Reference

Source: `@wxcloud/cli` package manifest version `2.3.3`, cross-checked with WeChat CloudRun CLI docs and Mini Program CloudRun CLI guide.

## Install And Help

```bash
npm install -g @wxcloud/cli
wxcloud help
wxcloud <command> --help
```

## Auth

### `wxcloud login`

Login with a WeChat AppID and CLI private key.

Flags:
- `-h, --help`
- `-a, --appId <appid>`: WeChat AppID.
- `-k, --privateKey <key>`: WeChat Cloud service private key.

Example:

```bash
wxcloud login --appId "$WXCLOUD_APPID" --privateKey "$WXCLOUD_PRIVATE_KEY"
```

### `wxcloud logout`

Logout of the CLI.

Flags:
- `-h, --help`

## Project Commands

### `wxcloud init [path]`

Initialize a project directory. `path` defaults to `.`.

Flags:
- `-h, --help`
- `-s, --template <name>`: Template name.

Templates:
- `wxcloudrun-springboot`
- `wxcloudrun-express`
- `wxcloudrun-django`
- `wxcloudrun-thinkphp-nginx`
- `wxcloudrun-golang`
- `wxcloudrun-laravel`
- `wxcloudrun-dotnet`
- `wxcloudrun-thinkphp-apache`
- `wxcloudrun-flask`
- `wxcloudrun-koa`

Example:

```bash
wxcloud init ./server --template wxcloudrun-express
```

### `wxcloud migrate [path]`

Migrate a project to CloudRun. `path` defaults to `.`.

Flags:
- `-h, --help`

### `wxcloud deploy`

Smart deploy a project.

Flags:
- `-e, --envId <envId>`: Environment ID.
- `-s, --serviceName <serviceName>`: Service name.
- `-p, --port <port>`: Port.
- `--dryRun`: Do not execute actual deployment.

Examples:

```bash
wxcloud deploy --dryRun
wxcloud deploy --envId "$WXCLOUD_ENV_ID" --serviceName "$WXCLOUD_SERVICE_NAME" --port 80
```

## Env

### `wxcloud env:list`

List environments.

Flags:
- `-h, --help`
- `--region <region>`: `ap-shanghai`, `ap-guangzhou`, or `ap-beijing`; defaults to `ap-shanghai`.
- `--json`: Output JSON.

## Service

Common region flag where available: `--region ap-shanghai|ap-guangzhou|ap-beijing`.

### `wxcloud service:list`

List services.

Flags:
- `-h, --help`
- `-e, --envId <envId>`
- `-s, --serviceName <serviceName>`
- `-p, --page <page>`
- `--region <region>`
- `--json`

### `wxcloud service:create`

Create a service.

Flags:
- `-h, --help`
- `-e, --envId <envId>`
- `-s, --serviceName <serviceName>`
- `--region <region>`
- `--isPublic`: Enable public access.
- `--json`

### `wxcloud service:config [action]`

Read or update service configuration. `action` defaults to `read`; use `update` to update.

Flags:
- `-h, --help`
- `-e, --envId <envId>`
- `-s, --serviceName <serviceName>`
- `--region <region>`
- `--noConfirm`: Skip confirmation when updating.
- `-c, --cpu <cpu>`
- `-m, --mem <mem>`
- `-n, --minNum <num>`
- `-x, --maxNum <num>`
- `--cpuThreshold <num>`
- `--memThreshold <num>`
- `-p, --envParams <aa=bb&cc=dd>`
- `--envParamsJson <json>`
- `-l, --customLogs <path>`

Examples:

```bash
wxcloud service:config read --envId "$WXCLOUD_ENV_ID" --serviceName "$WXCLOUD_SERVICE_NAME"
wxcloud service:config update --envId "$WXCLOUD_ENV_ID" --serviceName "$WXCLOUD_SERVICE_NAME" --minNum 1 --maxNum 3 --noConfirm
```

### `wxcloud service:remove`

Delete a service. Treat as destructive.

Flags:
- `-h, --help`
- `-e, --envId <envId>`
- `-s, --serviceName <serviceName>`
- `--region <region>`
- `--noConfirm`: Skip delete confirmation.

## Version And Run

### `wxcloud version:list`

List service versions.

Flags:
- `-h, --help`
- `-e, --envId <envId>`
- `-s, --serviceName <serviceName>`
- `-p, --page <page>`
- `--region <region>`
- `--json`

### `wxcloud run:deploy [path]`

Create a new version for a service. `path` defaults to `.`.

Flags:
- `-h, --help`
- `-e, --envId <envId>`
- `-s, --serviceName <serviceName>`
- `--region <region>`
- `--override`: Reuse old/default version configuration for omitted parameters.
- `--noConfirm`: Skip publish confirmation.
- `--targetDir <dir>`: Target directory for code package deployment.
- `--containerPort <port>`: Listening port.
- `--dockerfile <file>`: Dockerfile name.
- `--libraryImage <tag>`: Online image repository tag for image deployment.
- `--detach`: Return without displaying deployment logs.
- `--envParams <xx=a&yy=b>`: Environment variables, applied to this version and service settings.
- `--envParamsJson <json>`: Environment variables as JSON.
- `--releaseType FULL|GRAY`: Release strategy.
- `--remark <text>`: Version remark.

Examples:

```bash
wxcloud run:deploy --envId wxrun-id --serviceName demo --libraryImage demo-001-20220425111535 --containerPort 80 --releaseType FULL --remark test --noConfirm --detach
wxcloud run:deploy --targetDir=. --dockerfile=Dockerfile --containerPort=80 --envId=wxrun-id --serviceName=demo
wxcloud run:deploy --envId=wxrun-id --serviceName=demo --override
wxcloud run:deploy --noConfirm --envId=wxrun-id --serviceName=demo --override
```

### `wxcloud run:rollback`

Roll back to a previous version. Treat as production-impacting.

Flags:
- `-h, --help`
- `--region <region>`
- `--noConfirm`
- `--detach`
- `-e, --envId <envId>`
- `-s, --serviceName <serviceName>`
- `-v, --version <version>`
- `--json`

## Storage

Use `--mode storage` for object storage and `--mode staticstorage` for static resource storage.

### `wxcloud storage:upload [path]`

Upload a file or directory. `path` defaults to `.`.

Flags:
- `-h, --help`
- `-e, --envId <envId>`
- `--region <region>`
- `-r, --remotePath <path>`: Remote target directory.
- `-H, --header <header>`: Custom header. Repeatable.
- `-c, --concurrency <num>`: Upload concurrency.
- `-m, --mode staticstorage|storage`

Example:

```bash
wxcloud storage:upload /foo/bar/baz --envId=wxrun-id --mode=storage --remotePath=/
```

### `wxcloud storage:list [prefix]`

List files by prefix.

Flags:
- `-h, --help`
- `-e, --envId <envId>`
- `--region <region>`
- `--marker <marker>`
- `--max-keys <num>`: Default and maximum are 1000.
- `-d, --delimiter <delimiter>`
- `-j, --json`
- `-m, --mode staticstorage|storage`

### `wxcloud storage:delete`

Delete objects. Treat as destructive.

Flags:
- `-h, --help`
- `-e, --envId <envId>`
- `--region <region>`
- `-o, --object <path>`: Object path. Repeatable.
- `-p, --prefix <prefix>`: Path prefix, useful for deleting folders.
- `-m, --mode staticstorage|storage`

Examples:

```bash
wxcloud storage:delete -o /a.txt -o /b.txt --envId "$WXCLOUD_ENV_ID"
wxcloud storage:delete -p /old-assets/ --mode staticstorage --envId "$WXCLOUD_ENV_ID"
```

### `wxcloud storage:purge`

Refresh static storage cache. Treat as production-impacting.

Flags:
- `-h, --help`
- `-e, --envId <envId>`
- `--region <region>`

## Function

### `wxcloud function:upload [path]`

Upload/create a cloud function. `path` defaults to `.`.

Flags:
- `-h, --help`
- `-e, --envId <envId>`
- `-n, --name <name>`: Function name.
- `--remoteNpmInstall`: Install dependencies remotely.

Example:

```bash
wxcloud function:upload ./cloudfunctions/foo --envId "$WXCLOUD_ENV_ID" --name foo --remoteNpmInstall
```
