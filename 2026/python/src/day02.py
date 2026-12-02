from argparse import ArgumentParser
from collections import Counter

NOT_SOLVED = "NOT_SOLVED_YET"


def load_file(file: str) -> str:
    with open(file, "r") as fin:
        return fin.read()


def load_program(content: str) -> list[int]:
    mp = {k: v for v, k in enumerate("roygbv")}
    return [mp[e] for e in content.strip()]


def d_from_pos(pos: int, istr: int) -> int:
    return (istr - pos - 1) % 6 + 1


def run_prg(prg: list[int]) -> int:
    pos = 0
    d = 0
    for istr in prg:
        d += d_from_pos(pos, istr)
        pos = istr
    return d


def part1(content: str) -> str:
    return f"Answer Part 1: {run_prg(load_program(content))}"


def part2(content: str) -> str:
    prg = load_program(content)
    istr_cnt = Counter(prg)
    d = 0
    pos = 0
    while istr_cnt:
        nxt_istr = max(istr_cnt.keys(), key=lambda k: d_from_pos(pos, k))
        d += d_from_pos(pos, nxt_istr) + (istr_cnt[nxt_istr] - 1) * d_from_pos(
            nxt_istr, nxt_istr
        )
        del istr_cnt[nxt_istr]
        pos = nxt_istr
    return f"Answer Part 2: {d}"


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("input_file")
    args = parser.parse_args()
    content = load_file(args.input_file)
    print(part1(content))
    print(part2(content))
