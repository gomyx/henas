"""henas - dms parse for geographic coordinates, in Python"""
import sys

NAME = "henas"
NOUN = "point"


def split_units(text):
    return [line.strip() for line in text.splitlines() if line.strip()]


def read_source(path):
    if path == "-":
        return sys.stdin.read()
    with open(path, encoding="utf-8", errors="replace") as handle:
        return handle.read()


def run(args: list[str]) -> int:
    paths = []
    for arg in args:
        if arg.startswith("-") and arg != "-":
            print("%s: unknown option %s" % (NAME, arg), file=sys.stderr)
            return 2
        paths.append(arg)
    if len(paths) != 1:
        print("usage: henas [options] <file | ->", file=sys.stderr)
        return 2
    try:
        text = read_source(paths[0])
    except OSError as exc:
        print("%s: cannot read %s: %s" % (NAME, paths[0], exc.strerror or exc), file=sys.stderr)
        return 2
    units = split_units(text)
    print("%s: %d %s(s) read from %s" % (NAME, len(units), NOUN, paths[0]))
    return 0


if __name__ == "__main__":
    raise SystemExit(run(sys.argv[1:]))
