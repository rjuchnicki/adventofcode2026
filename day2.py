POSITIONS = {
    "r": 1,
    "o": 2,
    "y": 3,
    "g": 4,
    "b": 5,
    "v": 6,
}


def part1(program: str):
    dist = 0
    pos = 1
    for p in program:
        next_pos = POSITIONS[p]
        if next_pos <= pos:
            dist += (6 - pos) + next_pos
        else:
            dist += next_pos - pos

        pos = next_pos

    return dist


if __name__ == "__main__":
    with open("data/day2.txt") as f:
        program = f.read().strip()

    print(part1("obbvb"))
    print(part1(program))
