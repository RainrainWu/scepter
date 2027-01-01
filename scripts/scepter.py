#!/usr/bin/env python3
"""The one command of scepter: check, install or memory; see --help."""

import sys

from harness.entrypoints.command_line import main

if __name__ == "__main__":
    sys.exit(main())
