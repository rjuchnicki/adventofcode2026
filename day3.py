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

    rows, cols = len(grid), len(grid[0])
    for i in range(rows):
        for j in range(cols):
            if grid[i][j] != "#":
                continue

            for width in range(1, min(rows, cols)):
                for k in range(width):
                    if all(
                        0 <= x < rows and 0 <= y < cols and grid[x][y] == "#"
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


def get_trees(grid: list[str]) -> set[tuple[int, int]]:
    return {
        (i, j)
        for i in range(len(grid))
        for j in range(len(grid[0]))
        if grid[i][j] == "#"
    }


def corner_only_checking(
    grid: list[str], rotation_allowed: bool = False
) -> int:
    squares = 0
    trees = get_trees(grid)
    for row, col in trees:
        for row2, col2 in trees:
            dr, dc = row2 - row, col2 - col
            # We want: tree is not the same and the edge points down and to the right or just right.
            if not (dr >= 0 and dc > 0):
                continue
            elif not rotation_allowed and dr != 0:
                continue

            tree3 = (row2 + dc, col2 - dr)
            tree4 = (row + dc, col - dr)
            if tree3 in trees and tree4 in trees:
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

    print(corner_only_checking(grid))
    print(corner_only_checking(grid, rotation_allowed=True))
