#!/usr/bin/env python3
"""Build or execute wxcloud commands safely. Secrets are redacted in output."""
import argparse
import os
import shlex
import subprocess
import sys


def add_common(parser):
    parser.add_argument("--env-id", default=os.environ.get("WXCLOUD_ENV_ID"))
    parser.add_argument("--service-name", default=os.environ.get("WXCLOUD_SERVICE_NAME"))
    parser.add_argument("--region", choices=["ap-shanghai", "ap-guangzhou", "ap-beijing"])
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--execute", action="store_true", help="Run the command. Default is print-only.")
    parser.add_argument("--print", action="store_true", help="Print the command. Enabled by default when not executing.")


def append_common(cmd, args, include_service=False):
    if args.env_id:
        cmd += ["--envId", args.env_id]
    if include_service and args.service_name:
        cmd += ["--serviceName", args.service_name]
    if args.region:
        cmd += ["--region", args.region]
    if args.json:
        cmd.append("--json")


def main():
    parser = argparse.ArgumentParser(description="Build or execute wxcloud commands safely.")
    sub = parser.add_subparsers(dest="command", required=True)

    login = sub.add_parser("login")
    login.add_argument("--app-id", default=os.environ.get("WXCLOUD_APPID"), required=False)
    login.add_argument("--private-key", default=os.environ.get("WXCLOUD_PRIVATE_KEY"), required=False)
    login.add_argument("--execute", action="store_true")
    login.add_argument("--print", action="store_true")

    logout = sub.add_parser("logout")
    logout.add_argument("--execute", action="store_true")
    logout.add_argument("--print", action="store_true")

    help_cmd = sub.add_parser("help")
    help_cmd.add_argument("topic", nargs="?")
    help_cmd.add_argument("--execute", action="store_true")
    help_cmd.add_argument("--print", action="store_true")

    init = sub.add_parser("init")
    init.add_argument("--path", default=".")
    init.add_argument("--template")
    init.add_argument("--execute", action="store_true")
    init.add_argument("--print", action="store_true")

    migrate = sub.add_parser("migrate")
    migrate.add_argument("--path", default=".")
    migrate.add_argument("--execute", action="store_true")
    migrate.add_argument("--print", action="store_true")

    smart_deploy = sub.add_parser("deploy")
    add_common(smart_deploy)
    smart_deploy.add_argument("--port")
    smart_deploy.add_argument("--dry-run", action="store_true")

    function_upload = sub.add_parser("function:upload")
    add_common(function_upload)
    function_upload.add_argument("--path", default=".")
    function_upload.add_argument("--name")
    function_upload.add_argument("--remote-npm-install", action="store_true")

    for name in ["env:list", "service:list", "version:list"]:
        p = sub.add_parser(name)
        add_common(p)

    create = sub.add_parser("service:create")
    add_common(create)
    create.add_argument("--is-public", action="store_true")

    config = sub.add_parser("service:config")
    add_common(config)
    config.add_argument("action", nargs="?", default="read", choices=["read", "update"])
    config.add_argument("--no-confirm", action="store_true")
    config.add_argument("--cpu")
    config.add_argument("--mem")
    config.add_argument("--min-num")
    config.add_argument("--max-num")
    config.add_argument("--env-params")
    config.add_argument("--env-params-json")
    config.add_argument("--custom-logs")

    remove = sub.add_parser("service:remove")
    add_common(remove)
    remove.add_argument("--no-confirm", action="store_true")

    deploy = sub.add_parser("run:deploy")
    add_common(deploy)
    deploy.add_argument("--path", default=".")
    deploy.add_argument("--target-dir")
    deploy.add_argument("--dockerfile")
    deploy.add_argument("--container-port")
    deploy.add_argument("--library-image")
    deploy.add_argument("--release-type", choices=["FULL", "GRAY"])
    deploy.add_argument("--remark")
    deploy.add_argument("--override", action="store_true")
    deploy.add_argument("--no-confirm", action="store_true")
    deploy.add_argument("--detach", action="store_true")
    deploy.add_argument("--env-params")
    deploy.add_argument("--env-params-json")

    rollback = sub.add_parser("run:rollback")
    add_common(rollback)
    rollback.add_argument("--version")
    rollback.add_argument("--no-confirm", action="store_true")
    rollback.add_argument("--detach", action="store_true")

    storage_upload = sub.add_parser("storage:upload")
    add_common(storage_upload)
    storage_upload.add_argument("--path", default=".")
    storage_upload.add_argument("--remote-path")
    storage_upload.add_argument("--header", action="append")
    storage_upload.add_argument("--concurrency")
    storage_upload.add_argument("--mode", choices=["storage", "staticstorage"])

    storage_list = sub.add_parser("storage:list")
    add_common(storage_list)
    storage_list.add_argument("--prefix")
    storage_list.add_argument("--marker")
    storage_list.add_argument("--max-keys")
    storage_list.add_argument("--delimiter")
    storage_list.add_argument("--mode", choices=["storage", "staticstorage"])

    storage_delete = sub.add_parser("storage:delete")
    add_common(storage_delete)
    storage_delete.add_argument("--object", action="append")
    storage_delete.add_argument("--prefix")
    storage_delete.add_argument("--mode", choices=["storage", "staticstorage"])

    storage_purge = sub.add_parser("storage:purge")
    add_common(storage_purge)

    args = parser.parse_args()
    cmd = ["wxcloud", args.command]

    if args.command == "login":
        if not args.app_id or not args.private_key:
            parser.error("login requires --app-id and --private-key, or WXCLOUD_APPID and WXCLOUD_PRIVATE_KEY")
        cmd += ["--appId", args.app_id, "--privateKey", args.private_key]
    elif args.command == "logout":
        pass
    elif args.command == "help":
        if args.topic:
            cmd.append(args.topic)
    elif args.command == "init":
        cmd.append(args.path)
    elif args.command == "migrate":
        cmd.append(args.path)
    elif args.command == "deploy":
        append_common(cmd, args, include_service=True)
    elif args.command == "function:upload":
        cmd.append(args.path)
        append_common(cmd, args)
    elif args.command == "env:list":
        append_common(cmd, args)
    elif args.command in {"service:list", "service:create", "service:config", "service:remove", "version:list", "run:rollback"}:
        if args.command == "service:config":
            cmd.append(args.action)
        append_common(cmd, args, include_service=True)
    elif args.command == "run:deploy":
        cmd.append(args.path)
        append_common(cmd, args, include_service=True)
    elif args.command == "storage:upload":
        cmd.append(args.path)
        append_common(cmd, args)
    elif args.command == "storage:list":
        if args.prefix:
            cmd.append(args.prefix)
        append_common(cmd, args)
    elif args.command in {"storage:delete", "storage:purge"}:
        append_common(cmd, args)

    option_map = {
        "is_public": "--isPublic",
        "no_confirm": "--noConfirm",
        "cpu": "--cpu",
        "mem": "--mem",
        "min_num": "--minNum",
        "max_num": "--maxNum",
        "env_params": "--envParams",
        "env_params_json": "--envParamsJson",
        "custom_logs": "--customLogs",
        "target_dir": "--targetDir",
        "dockerfile": "--dockerfile",
        "container_port": "--containerPort",
        "library_image": "--libraryImage",
        "release_type": "--releaseType",
        "remark": "--remark",
        "override": "--override",
        "detach": "--detach",
        "version": "--version",
        "remote_path": "--remotePath",
        "header": "--header",
        "concurrency": "--concurrency",
        "mode": "--mode",
        "marker": "--marker",
        "max_keys": "--max-keys",
        "delimiter": "--delimiter",
        "object": "--object",
        "prefix": "--prefix",
        "template": "--template",
        "port": "--port",
        "dry_run": "--dryRun",
        "name": "--name",
        "remote_npm_install": "--remoteNpmInstall",
    }

    for attr, flag in option_map.items():
        if not hasattr(args, attr):
            continue
        value = getattr(args, attr)
        if value is True:
            cmd.append(flag)
        elif isinstance(value, list):
            for item in value:
                cmd += [flag, item]
        elif value not in (None, False):
            cmd += [flag, str(value)]

    redacted = []
    hide_next = False
    for part in cmd:
        if hide_next:
            redacted.append("***")
            hide_next = False
            continue
        redacted.append(part)
        if part == "--privateKey":
            hide_next = True

    printable = shlex.join(redacted)
    if args.print or not args.execute:
        print(printable)
    if args.execute:
        return subprocess.call(cmd)
    return 0


if __name__ == "__main__":
    sys.exit(main())
