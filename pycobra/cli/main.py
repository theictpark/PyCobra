from __future__ import annotations

import argparse
import sys

from pycobra.cli.commands.make import make_from_spec
from pycobra.cli.commands.serve import dev, serve
from pycobra.cli.commands.system import (
    PYCOBRA_VERSION,
    cmd_about,
    cmd_env_create,
    cmd_env_info,
    cmd_migrate,
    cmd_migrate_fresh,
    cmd_new,
    cmd_stub,
    cmd_test,
    cmd_tinker,
)

MAKE_COMMANDS: dict[str, str] = {
    "make:model": "Create a new model in app/models/",
    "make:controller": "Create a new controller in app/http/controllers/",
    "make:view": "Create a new view in resources/views/",
    "make:migration": "Create a new migration in database/migrations/",
    "make:middleware": "Create a new middleware in app/http/middleware/",
    "make:service": "Create a new service in app/services/",
    "make:repository": "Create a new repository in app/repositories/",
    "make:request": "Create a new form request in app/http/requests/",
    "make:resource": "Create a new API resource in app/http/resources/",
    "make:policy": "Create a new policy in app/policies/",
    "make:command": "Create a new console command in app/console/commands/",
    "make:event": "Create a new event in app/events/",
    "make:listener": "Create a new event listener in app/listeners/",
    "make:job": "Create a new queue job in app/jobs/",
    "make:notification": "Create a new notification in app/notifications/",
    "make:factory": "Create a new model factory in database/factories/",
    "make:seeder": "Create a new database seeder in database/seeders/",
    "make:test": "Create a new test in tests/feature/",
    "make:component": "Create a new component in app/components/",
}

STUB_COMMANDS: dict[str, tuple[str, str | None]] = {
    "migrate:rollback": ("Rollback the last database migration", None),
    "migrate:refresh": ("Reset and re-run all migrations", None),
    "migrate:status": ("Show the status of each migration", None),
    "db:seed": ("Seed the database with records", None),
    "db:show": ("Display information about the given database", None),
    "db:table": ("Display information about a database table", "table"),
    "route:list": ("List all registered routes", None),
    "route:cache": ("Create a route cache file", None),
    "route:clear": ("Remove the route cache file", None),
    "install:pyauth": ("Install PyAuth scaffolding", None),
    "install:pywire": ("Install PyWire scaffolding", None),
    "install:api": ("Install API scaffolding", None),
    "cache:clear": ("Flush the application cache", None),
    "cache:flush": ("Flush all cache stores", None),
    "config:cache": ("Create a cache file for faster configuration loading", None),
    "config:clear": ("Remove the configuration cache file", None),
    "queue:work": ("Start processing jobs on the queue", None),
    "queue:restart": ("Restart queue worker daemons", None),
    "queue:failed": ("List all of the failed queue jobs", None),
    "queue:retry": ("Retry failed queue jobs", "target"),
    "schedule:run": ("Run the scheduled commands", None),
    "schedule:work": ("Start the schedule worker", None),
    "schedule:list": ("List all scheduled tasks", None),
    "package:list": ("List installed PyCobra packages", None),
    "package:discover": ("Rebuild the cached package manifest", None),
    "package:publish": ("Publish package assets", None),
    "optimize": ("Cache framework bootstrap files", None),
    "optimize:clear": ("Remove cached bootstrap files", None),
}


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="cobra", description="PyCobra CLI")
    parser.add_argument("--version", action="version", version=f"PyCobra {PYCOBRA_VERSION}")
    subparsers = parser.add_subparsers(dest="command", required=False)

    subparsers.add_parser("list", help="List all available commands")
    subparsers.add_parser("help", help="Display help for PyCobra CLI")
    subparsers.add_parser("about", help="Display basic information about your application")

    new_parser = subparsers.add_parser("new", help="Create a new PyCobra project")
    new_parser.add_argument("name", help="Project directory name")

    serve_parser = subparsers.add_parser("serve", help="Start the PyCobra server")
    serve_parser.add_argument("--host", default="127.0.0.1", help="Host to bind (default: 127.0.0.1)")
    serve_parser.add_argument("--port", type=int, default=8000, help="Port to bind (default: 8000)")

    dev_parser = subparsers.add_parser("dev", help="Start server with auto-reload on file save")
    dev_parser.add_argument("--host", default="127.0.0.1", help="Host to bind (default: 127.0.0.1)")
    dev_parser.add_argument("--port", type=int, default=8000, help="Port to bind (default: 8000)")

    for cmd_name, help_text in MAKE_COMMANDS.items():
        p = subparsers.add_parser(cmd_name, help=help_text)
        p.add_argument("name", help="Name of the generated class/file")
        p.add_argument("--force", action="store_true", help="Overwrite if file already exists")

    test_parser = subparsers.add_parser("test", help="Run the application tests")
    test_parser.add_argument("--filter", dest="filter_name", default=None, help="Filter tests by name")

    subparsers.add_parser("env:info", help="Display environment information")
    subparsers.add_parser("env:create", help="Create a default .env file")
    subparsers.add_parser("tinker", help="Interact with your application")

    subparsers.add_parser("migrate", help="Create database tables from AppDbContext")
    fresh_parser = subparsers.add_parser("migrate:fresh", help="Drop and recreate database tables")
    fresh_parser.add_argument("model", nargs="?", default=None, help="Optional model name to recreate only its table")

    for cmd_name, (help_text, arg_name) in STUB_COMMANDS.items():
        p = subparsers.add_parser(cmd_name, help=help_text)
        if arg_name:
            p.add_argument(arg_name, help=f"Target {arg_name}")

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.command is None or args.command in ("list", "help"):
        parser.print_help()
        return 0
    if args.command == "about":
        return cmd_about()
    if args.command == "new":
        return cmd_new(args.name)
    if args.command == "serve":
        serve(host=args.host, port=args.port)
        return 0
    if args.command == "dev":
        dev(host=args.host, port=args.port)
        return 0
    if args.command in MAKE_COMMANDS:
        try:
            created = make_from_spec(args.command, args.name, force=args.force)
            print(f"Created: {created}")
            return 0
        except FileExistsError as exc:
            print(f"Error: {exc}", file=sys.stderr)
            return 1
    if args.command == "test":
        return cmd_test(filter_name=args.filter_name)
    if args.command == "env:info":
        return cmd_env_info()
    if args.command == "env:create":
        return cmd_env_create()
    if args.command == "tinker":
        return cmd_tinker()
    if args.command == "migrate":
        return cmd_migrate()
    if args.command == "migrate:fresh":
        return cmd_migrate_fresh(model_name=args.model)
    if args.command in STUB_COMMANDS:
        _, arg_name = STUB_COMMANDS[args.command]
        extra = getattr(args, arg_name, None) if arg_name else None
        return cmd_stub(args.command, extra=extra)

    parser.print_help()
    return 1


if __name__ == "__main__":
    sys.exit(main())
