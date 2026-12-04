from argparse import ArgumentParser
from itertools import combinations

NOT_SOLVED = "NOT_SOLVED_YET"


def load_map1(content: str) -> list[set[int]]:
    m = []
    for l in content.split("\n"):
        m.append(set())
        for i, c in enumerate(l):
            if c == "#":
                m[-1].add(i)
    for i in range(0):
        m.append(set())
    return m


def load_file(file: str) -> str:
    with open(file, "r") as fin:
        return fin.read()


def part1(content: str) -> str:
    m = load_map1(content)
    sc = 0
    for rix, row in enumerate(m):
        for left, right in combinations(row, 2):
            par_row = rix + abs(right - left)
            if par_row < len(m) and left in m[par_row] and right in m[par_row]:
                sc += 1
    return f"Answer Part 1: {sc}"


def part2(content: str) -> str:
    answer = NOT_SOLVED
    return f"Answer Part 2: {answer}"


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("input_file")
    args = parser.parse_args()
    content = load_file(args.input_file)
    print(part1(content))
    print(part2(content))
