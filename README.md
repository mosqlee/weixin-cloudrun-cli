# weixin-cloudrun-cli

Claude Code / Codex skill for operating [WeChat CloudRun (微信云托管)](https://cloud.weixin.qq.com/) from the command line with `@wxcloud/cli`.

## Supported Commands

- **Auth:** `login`, `logout`
- **Project:** `init`, `migrate`, `deploy`
- **Env:** `env:list`
- **Service:** `service:list`, `service:create`, `service:config`, `service:remove`
- **Version:** `version:list`, `run:deploy`, `run:rollback`
- **Storage:** `storage:upload`, `storage:list`, `storage:delete`, `storage:purge`
- **Function:** `function:upload`

## Installation

### Claude Code

```bash
git clone https://github.com/mosqlee/weixin-cloudrun-cli.git ~/.claude/skills/weixin-cloudrun-cli
```

### Codex

```bash
git clone https://github.com/mosqlee/weixin-cloudrun-cli.git ~/.codex/skills/weixin-cloudrun-cli
```

Or clone anywhere and symlink the appropriate directory.

## Prerequisites

```bash
npm install -g @wxcloud/cli
```

## Environment Variables

Set these before use (never commit real values):

```bash
export WXCLOUD_APPID="your-app-id"
export WXCLOUD_PRIVATE_KEY="your-private-key"
export WXCLOUD_ENV_ID="your-env-id"
export WXCLOUD_SERVICE_NAME="your-service-name"
```

## Safety

- All credential-sensitive examples use env var placeholders — no real secrets
- Helper script `scripts/wxcloud_cmd.py` redacts `--privateKey` values in output
- Destructive commands require confirmation by default

## Repo Structure

```
weixin-cloudrun-cli/
├── SKILL.md              # Claude Code skill
├── references/
│   └── commands.md       # Full command reference
├── scripts/
│   └── wxcloud_cmd.py    # Safe command builder (auto-redacts secrets)
├── codex/                # Codex version of the skill
│   ├── SKILL.md
│   ├── agents/
│   │   └── openai.yaml
│   ├── references/
│   │   └── commands.md
│   └── scripts/
│       └── wxcloud_cmd.py
└── LICENSE
```

## License

MIT
