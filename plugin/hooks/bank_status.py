#!/usr/bin/env python3
"""Print the configured Unfold banks whose search index is missing or out of date, as JSON.

The hub link (hooks/register.ts) runs this once at session start, so the rules
for finding banks stay in one place: search_on_prompt.find_banks, the same two
unfold.json files the search hook reads. Usage:

    bank_status.py <cwd>    ->    {"needs_build": ["<bank root>", ...]}

It uses search.py's cheap staleness check only, so it stays fast at 1 lakh
ideas. Bad input or a failure while checking prints {"needs_build": []} and
exits 0: this is a hint, never a blocker. A failed import exits non-zero, which
register.ts also reads as "no warning".
"""

from __future__ import annotations

import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "skills" / "unfold-read" / "scripts"))

from build_search import load_settings  # noqa: E402  pylint: disable=wrong-import-position
from search import index_needs_build  # noqa: E402  pylint: disable=wrong-import-position
from search_on_prompt import find_banks  # noqa: E402  pylint: disable=wrong-import-position


def needs_build(cwd: str | None) -> list[str]:
    """Returns the bank roots, repository scope first, whose index is missing or stale."""
    settings = load_settings()
    return [str(bank) for bank in find_banks(cwd) if index_needs_build(bank, settings)]


def main(argv: list[str] | None = None) -> int:
    """Prints {"needs_build": [...]}; always returns 0."""
    args = sys.argv[1:] if argv is None else argv
    try:
        banks = needs_build(args[0] if args else None)
    except Exception:  # pylint: disable=broad-exception-caught
        # A hint must never break the session start.
        banks = []
    print(json.dumps({"needs_build": banks}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
