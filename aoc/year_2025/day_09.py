"""Day 9"""

from aoc.shared import read_2d_coordinates

coordinates = read_2d_coordinates("year_2025/input_09.txt")


def part1() -> int:
    """Part 1."""

    max_area = 0

    for x1, y1 in coordinates:
        for x2, y2 in coordinates:
            if x1 == x2 and y1 == y2:
                continue
            area = (abs(x2 - x1) + 1) * (abs(y2 - y1) + 1)
            if area > max_area:
                max_area = area

    return max_area


def part2() -> int:
    """Part 2."""

    triples = []

    for x1, y1 in coordinates:
        for x2, y2 in coordinates:
            if x1 == x2 and y1 == y2:
                continue
            for x3, y3 in coordinates:
                if x1 == x3 and y1 == y3:
                    continue
                if x2 == x3 and y2 == y3:
                    continue
                triples.append(((x1, y1), (x2, y2), (x3, y3)))

    areas = {}

    for x1, y1, x2, y2, x3, y3 in triples:
        if x1 == x2:
            # The first two points are vertical
            if x2 == x3:
                # All three points are vertical so we need max y vs min y
                height = max(y1, y2, y3) - min(y1, y2, y3) + 1
                areas[(x1, y1, x2, y2, x3, y3)] = height
            else:
                # First two points vertical, third is not
                base = abs(x3 - x1) + 1
                height = abs(y1 - y2) + 1
                areas[(x1, y1, x2, y2, x3, y3)] = base * height

        # Either x1,y1 and x2,y2 are colinear, or x2,y2 and x3,y3, or x1,y1 and x3,y3
        if (x2 - x1) * (y3 - y2) == (y2 - y1) * (x3 - x2):
            triples.remove(((x1, y1), (x2, y2), (x3, y3)))

    print(len(triples))


if __name__ == "__main__":
    print("Part 1:", part1())
    print("Part 2:", part2())
