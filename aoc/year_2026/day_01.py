"""Day 1"""

from collections import Counter
from functools import reduce
from aoc.shared import read_ints_from_file

lines = read_ints_from_file("year_2026/input_01.txt")


def part1() -> int:
    """Part 1."""

    c = Counter(lines)
    return reduce(lambda acc, val: acc * val, (v for v, _ in c.most_common(3)))


def part2() -> int:
    """Part 2."""

    c = Counter(lines)
    return reduce(lambda acc, val: acc * val, (v for v, _ in c.most_common()[-3:]))


if __name__ == "__main__":
    print("Part 1:", part1())
    print("Part 2:", part2())
