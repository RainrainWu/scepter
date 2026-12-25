#!/usr/bin/env python3
"""Install scepter into the work configuration folder, ~/.claude-work by default.

Usage, from the repository root: uv run scripts/install.py [--work-home <folder>] [--link-into <folder>]
From elsewhere, add --project <repository> after uv run, or uv will not find the dependencies.
Symlinks profile/CLAUDE.md, profile/output-specs.md and skills, and renders each agent definition
with this machine's expanded path in place of the home placeholder, linking its references and
assets back to this repository. Safe to re-run; re-run it after pulling a change to an agent
definition. Real files and folders are never overwritten, and only the agents an earlier install put
there are replaced; when anything would be, it prints why and installs nothing. With --link-into it
then links each skill and agent into that folder too, for a session that reads another one, such as
~/.claude in the cloud; what the user has there stays, with a warning. The code lives in harness/
with the checker: planning in use_cases/install.py, the disk in adapters/work_home.py.
"""

import sys

from harness.entrypoints.install import main

if __name__ == "__main__":
    sys.exit(main())
