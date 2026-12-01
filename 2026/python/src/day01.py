from argparse import ArgumentParser
from collections import Counter
from math import prod

NOT_SOLVED = "NOT_SOLVED_YET"


def load_file(file: str) -> str:
    with open(file, "r") as fin:
        return fin.read()


def part1(content: str) -> str:
    counts = Counter([int(e.strip()) for e in content.splitlines()])
    answer = str(prod(sorted(counts.keys(), key=lambda k: counts[k])[-3:]))
    return f"Answer Part 1: {answer}"


def part2(content: str) -> str:
    counts = Counter([int(e.strip()) for e in content.splitlines()])
    answer = str(prod(sorted(counts.keys(), key=lambda k: counts[k])[:3]))
    return f"Answer Part 2: {answer}"


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("input_file")
    args = parser.parse_args()
    content = load_file(args.input_file)
    print(part1(content))
    print(part2(content))
