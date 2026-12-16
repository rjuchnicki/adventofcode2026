from collections import Counter

POSITIONS = {
    "r": 1,
    "o": 2,
    "y": 3,
    "g": 4,
    "b": 5,
    "v": 6,
}


def get_distance(pos: int, next_pos: int):
    if next_pos <= pos:
        return (6 - pos) + next_pos
    else:
        return next_pos - pos


def part1(program: str):
    dist = 0
    pos = 1
    for p in program:
        next_pos = POSITIONS[p]
        dist += get_distance(pos, next_pos)
        pos = next_pos

    return dist


def part2(program: str):
    # For the instruction characters that appear in our program, determine the order they should be rearranged in
    # to maximize distance.
    instructions = set(program)
    pos = 1
    order: list[str] = []
    while len(instructions) > 0:
        furthest = max(
            instructions,
            key=lambda instruction: get_distance(pos, POSITIONS[instruction]),
        )
        order.append(furthest)
        instructions.remove(furthest)
        pos = POSITIONS[furthest]

    counts = Counter(program)
    dist = 0
    pos = 1
    for o in order:
        next_pos = POSITIONS[o]
        dist += get_distance(pos, next_pos)
        pos = next_pos
        dist += 6 * (counts[o] - 1)

    return dist


if __name__ == "__main__":
    with open("data/day2.txt") as f:
        program = f.read().strip()

    # Expected 16
    print(part1("obbvb"))
    print(part1(program))

    # Expected 33
    print(part2("vrvbvg"))
    print(part2(program))
