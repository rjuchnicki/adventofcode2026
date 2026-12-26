import re
from collections import deque
from itertools import chain, product


def apply_op(input: int, op: str) -> int:
    if m := re.fullmatch(r"\[(\d+)\]", op):
        return int(str(input) + m.group(1))
    elif m := re.fullmatch(r"\[\*(\d+)\]", op):
        return input * int(m.group(1))
    elif m := re.fullmatch(r"\[/(\d+)\]", op):
        return input // int(m.group(1))
    elif m := re.fullmatch(r"\[(\d+)->(\d+)\]", op):
        return int(str(input).replace(m.group(1), m.group(2)))
    elif op == "[oct]":
        return int(f"{input:o}")
    elif m := re.fullmatch(r"\[bksp\]", op):
        return input // 10
    else:
        raise ValueError(f"Invalid operation: {op}")


def part1(ops: list[str]) -> int:
    results: set[int] = set()
    for p in chain.from_iterable(product(ops, repeat=i) for i in range(1, 4)):
        result = 0
        for op in p:
            result = apply_op(result, op)

        results.add(result)

    return sum(results)


def part2(ops: list[str]) -> int:
    visited: set[int] = set()
    q = deque([0])
    while len(q) > 0:
        input = q.popleft()
        visited.add(input)
        for op in ops:
            next = apply_op(input, op)
            if next < 10_000 and next not in visited:
                q.append(next)

    return sum(visited)


if __name__ == "__main__":
    with open("data/day5.txt") as f:
        ops = f.read().strip().split(" ")

    sample_input: list[str] = list(
        "[9] [*9] [/2] [1->9] [oct] [bksp]".split(" ")
    )
    assert part1(sample_input) == 4268
    assert part2(sample_input) == 35332647

    print(part1(ops))
    print(part2(ops))
