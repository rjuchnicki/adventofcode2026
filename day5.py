import re
from itertools import chain, product


def part1(ops: list[str]) -> int:
    results: set[int] = set()
    for p in chain.from_iterable(product(ops, repeat=i) for i in range(1, 4)):
        result = 0
        for op in p:
            if m := re.fullmatch(r"\[(\d+)\]", op):
                result *= 10
                result += int(m.group(1))
            elif m := re.fullmatch(r"\[\*(\d+)\]", op):
                result *= int(m.group(1))
            elif m := re.fullmatch(r"\[/(\d+)\]", op):
                result //= int(m.group(1))
            elif m := re.fullmatch(r"\[(\d+)->(\d+)\]", op):
                result = int(str(result).replace(m.group(1), m.group(2)))
            elif m := re.fullmatch(r"\[oct\]", op):
                result = int(f"{result:o}")
            elif m := re.fullmatch(r"\[bksp\]", op):
                result //= 10

        results.add(result)

    return sum(results)


if __name__ == "__main__":
    with open("data/day5.txt") as f:
        ops = f.read().strip().split(" ")

    assert part1("[9] [*9] [/2] [1->9] [oct] [bksp]".split(" ")) == 4268

    print(part1(ops))
