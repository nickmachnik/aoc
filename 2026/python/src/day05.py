from argparse import ArgumentParser
from collections.abc import Callable
from re import findall

type Button = Callable[[str], str]


def load_file(file: str) -> str:
    with open(file, "r") as fin:
        return fin.read()


def bskp(s: str) -> str:
    res = s[:-1]
    if res == "":
        return "0"
    return res


def soct(s: str) -> str:
    return oct(int(s))[2:]


def sapp(s: str, d: str) -> str:
    if s == "0":
        return d
    return s + d


def make_button(tok: str) -> Button:
    if tok == "[bksp]":
        return bskp
    elif tok == "[oct]":
        return soct
    # buttons with numbers
    nums = findall(r"\d+", tok)
    if len(nums) == 2:
        strnums = [str(e) for e in nums]
        return lambda s: s.replace(strnums[0], strnums[1])
    # only one num
    num = int(nums[0])
    if "*" in tok:
        return lambda s: str(eval(s) * num)
    elif "/" in tok:
        return lambda s: str(eval(s) // num)
    else:
        return lambda s: sapp(s, str(num))


def part1(content: str) -> str:
    buttons = [make_button(tok) for tok in content.split()]
    nums = set("0")
    for _ in range(3):
        nums = {b(s) for b in buttons for s in nums}
    res = sum(int(e) for e in nums)
    return f"Answer Part 1: {res}"


def make_four_digit_button(button: Button) -> Button:
    def new_button(s: str) -> str:
        res = button(s)
        if len(res) > 4:
            return s
        return res

    return new_button


def part2(content: str) -> str:
    buttons = [make_four_digit_button(make_button(tok)) for tok in content.split()]
    pre = set("0")
    while True:
        post = {b(s) for b in buttons for s in pre}
        if pre == post:
            break
        pre = post
    res = sum(int(e) for e in post)
    return f"Answer Part 2: {res}"


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("input_file")
    args = parser.parse_args()
    content = load_file(args.input_file)
    print(part1(content))
    print(part2(content))
