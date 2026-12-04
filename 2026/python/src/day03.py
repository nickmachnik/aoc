from argparse import ArgumentParser
from itertools import combinations

NOT_SOLVED = "NOT_SOLVED_YET"


def load_file(file: str) -> str:
    with open(file, "r") as fin:
        return fin.read()


def load_map1(content: str) -> list[set[int]]:
    m = []
    for l in content.split("\n"):
        m.append(set())
        for i, c in enumerate(l):
            if c == "#":
                m[-1].add(i)
    return m


def part1(content: str) -> str:
    m = load_map1(content)
    sc = 0
    for rix, row in enumerate(m):
        for left, right in combinations(row, 2):
            par_row = rix + abs(right - left)
            if par_row < len(m) and left in m[par_row] and right in m[par_row]:
                sc += 1
    return f"Answer Part 1: {sc}"


def load_map2(content: str) -> list[tuple[int, int]]:
    m = []
    for rix, l in enumerate(content.split("\n")):
        for cix, c in enumerate(l):
            if c == "#":
                m.append((rix, cix))
    return m


def get_par_points(
    ta: tuple[int, int], tb: tuple[int, int]
) -> tuple[tuple[int, int], tuple[int, int]]:
    rd = abs(tb[0] - ta[0])
    cd = ta[1] - tb[1]
    pp1 = (ta[0] + cd, ta[1] + rd)
    pp2 = (tb[0] + cd, tb[1] + rd)
    return (pp1, pp2)


def part2(content: str) -> str:
    m = load_map2(content)
    lu = set(m)
    sc = 0
    for tix, upper_left in enumerate(m):
        for lower_left in m[tix + 1 :]:
            par_points = get_par_points(upper_left, lower_left)
            if par_points[0] in lu and par_points[1] in lu:
                sc += 1
        lu.remove(upper_left)
    return f"Answer Part 2: {sc}"


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("input_file")
    args = parser.parse_args()
    content = load_file(args.input_file)
    print(part1(content))
    print(part2(content))
