#!/usr/bin/env python3
"""write-tags.py: write scopeless SakuraScript tags and print them
to standard output.

Usage:
  write-tags.py <specification...>
  write-tags.py -h                 show this help (also --help, help)

Specifications (these names belong to this interface; they are not
the tags' own names):
  newline                 write \\n
  surface <id>            write \\s[<id>]
  wait <ms>               write \\_w[<ms>]
  balloontimeout <sec>    write \\![set,balloontimeout,<sec>]
  e                       write \\e

Specifications may be combined in one call and apply in order.
The tags are printed only when every specification is valid; on a
usage error nothing is printed. This tool touches no file:
appending the tags to the script is the caller's job, e.g.
  write-tags.py e >> script.txt
Exit codes: 0 ok, 2 usage error.
Self-contained: no shared module."""
import re
import sys


def build_tags(args):
    """Turn specifications into the tag string, or None on misuse."""
    out = []
    i = 0
    while i < len(args):
        a = args[i]
        if a == "newline":
            out.append("\\n")
        elif a == "e":
            out.append("\\e")
        elif a == "surface" and i + 1 < len(args) \
                and re.fullmatch(r"-?[0-9]+", args[i + 1]):
            out.append(f"\\s[{args[i + 1]}]")
            i += 1
        elif a == "wait" and i + 1 < len(args) and args[i + 1].isdigit():
            out.append(f"\\_w[{args[i + 1]}]")
            i += 1
        elif a == "balloontimeout" and i + 1 < len(args) \
                and args[i + 1].isdigit():
            out.append(f"\\![set,balloontimeout,{args[i + 1]}]")
            i += 1
        else:
            return None
        i += 1
    return "".join(out)


def main() -> int:
    args = sys.argv[1:]
    if args in (["-h"], ["--help"], ["help"]):
        print(__doc__)
        return 0
    tags = build_tags(args) if args else None
    if not tags:
        print("unknown or incomplete specification", file=sys.stderr)
        return 2
    sys.stdout.write(tags)
    return 0


if __name__ == "__main__":
    sys.exit(main())
