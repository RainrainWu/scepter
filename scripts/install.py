#!/usr/bin/env python3
"""Install scepter into the work configuration folder; see --help and the README's Install section."""

import sys

from harness.entrypoints.install import main

if __name__ == "__main__":
    sys.exit(main())
