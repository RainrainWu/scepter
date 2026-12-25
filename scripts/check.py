#!/usr/bin/env python3
"""Check scepter against every rule in its CLAUDE.md that a tool can decide; see --help."""

import sys

from harness.entrypoints.check import main

if __name__ == "__main__":
    sys.exit(main())
