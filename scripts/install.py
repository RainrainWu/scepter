#!/usr/bin/env python3
"""Runs `scepter.py install` for hosts set up before it; remove once none of them calls this file."""

import sys

from harness.entrypoints.command_line import main

if __name__ == "__main__":
    sys.exit(main(["install", *sys.argv[1:]]))
