#!/bin/env python3

import os
import sys
from pathlib import Path

import uvicorn

here = Path(__file__).resolve()


def main(prog_name: str | None = None, args: list[str] | None = None):
    if args is None:
        args = sys.argv.copy()
        prog_name = args.pop(0)

    if not prog_name:
        prog_name = os.fspath(here)

    args = args.copy()
    args.insert(0, "--factory")
    args.insert(1, "secret_guest.server:get_application")

    uvicorn.main.main(args=args, prog_name=prog_name)


if __name__ == "__main__":
    main()
