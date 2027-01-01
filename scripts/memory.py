#!/usr/bin/env python3
"""Check the format, size and review dates of the agents' memory; see --help."""

import sys

from harness.entrypoints.memory import main

if __name__ == "__main__":
    sys.exit(main())
