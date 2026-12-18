from collections import Counter
from math import prod


def part1(ids: list[int]) -> int:
    c = Counter(ids)
    return prod(i for i, _ in c.most_common(3))


def part2(ids: list[int]) -> int:
    c = Counter(ids)
    return prod(i for i, _ in c.most_common()[:-4:-1])


if __name__ == "__main__":
    with open("data/day1.txt") as f:
        ids = [int(l) for l in f.readlines()]

    print(part1(ids))
    print(part2(ids))
