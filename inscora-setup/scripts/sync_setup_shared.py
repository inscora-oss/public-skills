#!/usr/bin/env python3
"""Copy the shared setup files into every skill of this plugin.

Each ``setup-*`` skill, and the ``inscora-setup`` orchestrator, carries its own copy of the files under ``setup-shared/`` in its
``references/`` folder, so a skill still works when it is installed or uploaded on its
own. Run without arguments to write the copies, or with ``--check`` to exit 1 when a
copy differs from its source.
"""

import argparse
import sys
from pathlib import Path

PLUGIN_DIRECTORY = Path(__file__).resolve().parent.parent
SHARED_DIRECTORY = PLUGIN_DIRECTORY / "setup-shared"
SKILLS_DIRECTORY = PLUGIN_DIRECTORY / "skills"
ORCHESTRATOR_SKILL = "inscora-setup"


def main() -> int:
    """Write or check the shared copies and return the process exit code."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="report stale copies instead of writing them")
    arguments = parser.parse_args()

    stale_copies = []
    for skill_directory in sorted([*SKILLS_DIRECTORY.glob("setup-*"), SKILLS_DIRECTORY / ORCHESTRATOR_SKILL]):
        for shared_file in sorted(SHARED_DIRECTORY.iterdir()):
            copy = skill_directory / "references" / shared_file.name
            content = shared_file.read_text(encoding="utf-8")
            if copy.exists() and copy.read_text(encoding="utf-8") == content:
                continue
            stale_copies.append(copy.relative_to(PLUGIN_DIRECTORY))
            if not arguments.check:
                copy.parent.mkdir(parents=True, exist_ok=True)
                copy.write_text(content, encoding="utf-8")

    for copy in stale_copies:
        print(f"{'stale' if arguments.check else 'updated'}: {copy}")
    return 1 if arguments.check and stale_copies else 0


if __name__ == "__main__":
    sys.exit(main())
