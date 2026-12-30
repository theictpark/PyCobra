from __future__ import annotations

import argparse
import sys

from pycobra.cli.commands.serve import dev, serve


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="cobra", description="PyCobra CLI")
    subparsers = parser.add_subparsers(dest="command", required=True)

    serve_parser = subparsers.add_parser("serve", help="Start the PyCobra server")
    serve_parser.add_argument("--host", default="127.0.0.1", help="Host to bind (default: 127.0.0.1)")
    serve_parser.add_argument("--port", type=int, default=8000, help="Port to bind (default: 8000)")

    dev_parser = subparsers.add_parser("dev", help="Start server with auto-reload on file save")
    dev_parser.add_argument("--host", default="127.0.0.1", help="Host to bind (default: 127.0.0.1)")
    dev_parser.add_argument("--port", type=int, default=8000, help="Port to bind (default: 8000)")

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.command == "serve":
        serve(host=args.host, port=args.port)
        return 0
    if args.command == "dev":
        dev(host=args.host, port=args.port)
        return 0

    parser.print_help()
    return 1


if __name__ == "__main__":
    sys.exit(main())
