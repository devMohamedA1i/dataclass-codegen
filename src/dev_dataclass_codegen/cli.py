"""CLI for dev-dataclass-codegen."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from . import __version__
from .core import generate_dataclasses, render_module


def build_parser():
    p = argparse.ArgumentParser(
        prog="dev-dataclass-codegen", description="Generate dataclasses from JSON Schema."
    )
    p.add_argument("schema", type=Path)
    p.add_argument("--name", default="Model", help="root class name")
    p.add_argument("--output", "-o", type=Path)
    p.add_argument("--dry-run", action="store_true", help="print a summary instead of code")
    p.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    return p


def main(argv=None):
    args = build_parser().parse_args(argv)
    try:
        schema = json.loads(args.schema.read_text(encoding="utf-8"))
        if args.dry_run:
            info = generate_dataclasses(schema, root_name=args.name)
            print(
                json.dumps(
                    {
                        "classes": [c[0] for c in info["classes"]],
                        "enums": [e[0] for e in info["enums"]],
                    },
                    indent=2,
                )
            )
            return 0
        code = render_module(schema, root_name=args.name)
        if args.output:
            args.output.write_text(code, encoding="utf-8")
            print(f"wrote {len(code.splitlines())} lines to {args.output}")
        else:
            sys.stdout.write(code)
        return 0
    except Exception as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
