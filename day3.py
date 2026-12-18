def part1(grid: list[str]) -> int:
    squares = 0
    for width in range(1, min(len(grid), len(grid[0]))):
        for i in range(len(grid) - width):
            for j in range(len(grid[0]) - width):
                if all(
                    grid[x][y] == "#"
                    for x, y in (
                        (i, j),
                        (i + width, j),
                        (i, j + width),
                        (i + width, j + width),
                    )
                ):
                    squares += 1

    return squares


if __name__ == "__main__":
    with open("data/day3.txt") as f:
        grid = [l.strip() for l in f.readlines()]

    assert part1(["#..#", ".##.", ".##.", "#..#"]) == 2

    print(part1(grid))
