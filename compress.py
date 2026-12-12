import argparse
import re
from collections import Counter

NUMBER = re.compile(r"\b\d+(?:\.\d+)?\b")
UUID = re.compile(r"\b[0-9a-fA-F]{8}-[0-9a-fA-F-]{27}\b")


def template(line):
    value = UUID.sub("<uuid>", line.strip())
    return NUMBER.sub("<number>", value)


def compress(lines, minimum):
    counts = Counter(template(line) for line in lines if line.strip())
    for shape, count in sorted(counts.items(), key=lambda item: (-item[1], item[0])):
        if count >= minimum:
            print(f"{count} {shape}")
    return counts


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("log", type=argparse.FileType("r", encoding="utf-8"))
    parser.add_argument("--min-count", type=int, default=2)
    args = parser.parse_args()
    compress(args.log, args.min_count)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
