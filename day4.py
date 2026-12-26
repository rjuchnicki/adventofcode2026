def part1(barcodes: list[str]) -> int:
    instructions = 0
    for b in barcodes:
        for window in range(1, len(b) + 1):
            if all(
                len(set(b[start::window]) - {"?"}) <= 1
                for start in range(0, window)
            ):
                instructions += window
                break

    return instructions


def part2(barcodes: list[str]) -> int:
    return part1(["".join(barcodes)])


if __name__ == "__main__":
    with open("data/day4.txt") as f:
        barcodes = [l.strip() for l in f.readlines()]

    small_input_barcodes = [
        "rgbrgbrgbr",
        "?rv",
        "o??v???y",
        "??bg?v??",
        "??b?????",
        "???",
    ]
    assert part1(small_input_barcodes) == 16
    small_input_barcodes = rows = [
        "rro??",
        "?g",
        "?g???",
        "??r?????",
        "??g?",
        "??",
        "yy?v?o",
        "???v",
        "b?g??",
        "?y??v?or",
        "????r?o",
        "??",
        "?????",
        "?r??v?r",
    ]
    assert part2(small_input_barcodes) == 16

    print(part1(barcodes))
    print(part2(barcodes))
d
