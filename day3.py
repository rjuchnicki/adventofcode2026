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


def part2(grid: list[str]) -> int:
    squares = 0

    for i in range(len(grid)):
        for j in range(len(grid[0])):
            print(i, j)
            for width in range(1, min(len(grid), len(grid[0]))):
                for k in range(width):
                    if all(
                        0 <= x < len(grid)
                        and 0 <= y < len(grid[0])
                        and grid[x][y] == "#"
                        for x, y in (
                            (i, j),
                            (i + width - k, j + k),
                            # (i + width, j + k - (width - k))
                            (i + width, j + 2 * k - width),
                            # (i + width - (width - k), j + 2 * k - width - k),
                            (i + k, j + k - width),
                        )
                    ):
                        squares += 1

    return squares


if __name__ == "__main__":
    with open("data/day3.txt") as f:
        grid = [l.strip() for l in f.readlines()]

    assert part1(["#..#", ".##.", ".##.", "#..#"]) == 2
    assert part2([".#...", "....#", ".....", "#....", "...#."]) == 1
    assert (
        part2(
            [
                "..#....",
                "....#..",
                ".#....#",
                "...#...",
                "#....#.",
                "..#....",
                "....#..",
            ]
        )
        == 6
    )

    print(part1(grid))
    print(part2(grid))
