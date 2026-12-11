#!/usr/bin/env python3
"""Fail when a file of this plugin carries something that must not be public.

Scans every text file under the plugin for internal host names, internal identifiers and
credential-shaped strings, and exits 1 listing each hit. Run it before every release and in CI.
"""

import re
import sys
from pathlib import Path

PLUGIN_DIRECTORY = Path(__file__).resolve().parent.parent
TEXT_SUFFIXES = {".md", ".json", ".py", ".txt", ".yml", ".yaml"}

FORBIDDEN = {
    "non-production Inscora host": re.compile(r"inscora\.dev|localhost|127\.0\.0\.1", re.I),
    "Inscora e-mail address": re.compile(r"[A-Za-z0-9._%+-]+@inscora\.com(?<!support@inscora\.com)", re.I),
    "internal ticket": re.compile(r"\bCS-\d{3,}\b"),
    "private repository path": re.compile(r"inscora-skills|plugins/support|webapp-api"),
    "feature gate": re.compile(r"feature-integration-|statsig", re.I),
    "credential-shaped string": re.compile(r"\b(?:eyJ[A-Za-z0-9_-]{20,}|sk-[A-Za-z0-9]{20,}|ghp_[A-Za-z0-9]{20,})"),
}


def main() -> int:
    """Print every forbidden match and return the process exit code."""
    hits = []
    for path in sorted(PLUGIN_DIRECTORY.rglob("*")):
        if not path.is_file() or path.suffix not in TEXT_SUFFIXES or path == Path(__file__).resolve():
            continue
        for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
            for label, pattern in FORBIDDEN.items():
                if pattern.search(line):
                    hits.append(f"{path.relative_to(PLUGIN_DIRECTORY)}:{number}: {label}")
    for hit in hits:
        print(hit)
    return 1 if hits else 0


if __name__ == "__main__":
    sys.exit(main())
