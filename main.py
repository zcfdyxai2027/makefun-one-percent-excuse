"""
Deterministic offline entry for make.fun bounty: The One Percent Excuse.
Prints a single-line English excuse a laptop gives right before dying at 1%.
Zero external dependencies, zero network access.
"""

EXCUSE = "I warned you at 20%, begged at 10%, and threatened at 5%, so don't cry over my corpse now; I'm not dying, I'm just finally leaving you on read."


def main() -> int:
    print(EXCUSE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
