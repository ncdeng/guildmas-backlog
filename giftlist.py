#!/usr/bin/env python3
"""giftlist: a tiny command-line gift-list helper.

Reads a plain-text gift list (one gift per line) and prints a numbered list.
"""
import argparse
import sys


def load_gifts(path):
    with open(path, encoding="utf-8") as f:
        lines = f.read().splitlines()
    # TODO(backlog): lines starting with "#" are comments in the gift list file,
    # and blank lines are just spacing, but both are currently counted as gifts.
    return [line.strip() for line in lines]


def format_list(gifts):
    out = [f"{i}. {gift}" for i, gift in enumerate(gifts, 1)]
    out.append(f"Total: {len(gifts)} gift(s)")
    return "\n".join(out)


def main(argv=None):
    parser = argparse.ArgumentParser(description="Print a numbered gift list.")
    parser.add_argument("file", help="gift list file, one gift per line")
    args = parser.parse_args(argv)
    try:
        gifts = load_gifts(args.file)
    except OSError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    print(format_list(gifts))
    return 0


if __name__ == "__main__":
    sys.exit(main())
