#!/usr/bin/env python3
"""write-sentence.py: write one sentence of the talk under
construction and print it to standard output.

Usage:
  write-sentence.py --main <text...>   sentence spoken by \\0
  write-sentence.py --sub <text...>    sentence spoken by \\1
  (with no <text...>, the sentence is read from standard input)
  write-sentence.py -h                 show this help (also --help, help)

Exactly one of --main / --sub is required. The sentence is escaped
(backslash doubled, "%" -> "\\%", raw newlines become the \\n tag),
the scope symbol is prefixed, and the fragment is printed. This
tool touches no file: appending the fragment to the script is the
caller's job, e.g.  write-sentence.py --main ... >> script.txt
Exit codes: 0 ok, 2 usage error (nothing is printed on error).
Self-contained: no shared module."""
import sys


def escape_sakura(text: str) -> str:
    """Escape a sentence body: backslash doubled, "%" -> "\\%".
    Raw newlines cannot appear in a script, so they become the
    \\n line-break tag."""
    text = text.replace("\\", "\\\\").replace("%", "\\%")
    return "\\n".join(text.splitlines())


def main() -> int:
    args = sys.argv[1:]
    if args in (["-h"], ["--help"], ["help"]):
        print(__doc__)
        return 0
    scope = None
    if args[:1] == ["--main"]:
        scope, args = "\\0", args[1:]
    elif args[:1] == ["--sub"]:
        scope, args = "\\1", args[1:]
    if scope is None or args[:1] in (["--main"], ["--sub"]):
        print("specify exactly one of --main / --sub", file=sys.stderr)
        return 2
    text = " ".join(args) if args else sys.stdin.read()
    text = text.strip("\n")
    if not text.strip():
        print("empty sentence", file=sys.stderr)
        return 2
    sys.stdout.write(scope + escape_sakura(text))
    return 0


if __name__ == "__main__":
    sys.exit(main())
