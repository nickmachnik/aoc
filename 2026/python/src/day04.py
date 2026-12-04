from argparse import ArgumentParser
from itertools import batched

NOT_SOLVED = "NOT_SOLVED_YET"


def load_file(file: str) -> str:
    with open(file, "r") as fin:
        return fin.read()


def load_barcodes(content: str) -> list[str]:
    return [l.strip() for l in content.splitlines()]


def is_valid_instr_len(t: str, l: int) -> tuple[bool, list[str]]:
    cand = ["?"] * l
    for sub in batched(t, l):
        for i in range(len(sub)):
            if cand[i] == "?":
                cand[i] = sub[i]
            elif sub[i] != "?" and cand[i] != sub[i]:
                return False, cand
    return True, cand


def find_valid_instr(t: str, min_len: int = 1) -> str:
    found = False
    cand = ""  # to make pyright happy
    while not found:
        found, cand = is_valid_instr_len(t, min_len)
        min_len += 1
    return "".join([e if e != "?" else "r" for e in cand])


def part1(content: str) -> str:
    cum_cost = 0
    for bc in load_barcodes(content):
        cum_cost += len(find_valid_instr(bc))
    return f"Answer Part 1: {cum_cost}"


def part2(content: str) -> str:
    bc = "".join(load_barcodes(content))
    instr = find_valid_instr(bc)
    return f"Answer Part 2: {len(instr)}"


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("input_file")
    args = parser.parse_args()
    content = load_file(args.input_file)
    print(part1(content))
    print(part2(content))
