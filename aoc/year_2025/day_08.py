"""Day 8"""

import math

from aoc.shared import read_file_lines

lines = [
    tuple(map(int, line.split(",")))
    for line in read_file_lines("year_2025/input_08.txt")
]


class Node:

    x: int
    y: int
    z: int
    circuit: int

    def __init__(self, x: int, y: int, z: int) -> None:
        self.x = x
        self.y = y
        self.z = z
        self.circuit = 0

    def __repr__(self) -> str:
        v = f"Node({self.x}, {self.y}, {self.z}, circuit="
        if self.circuit == 0:
            v += "NA"
        else:
            v += str(self.circuit)
        v += ")"
        return v

    @staticmethod
    def from_tuple(t: tuple[int, int, int]) -> "Node":
        return Node(t[0], t[1], t[2])

    def distance(self, other: "Node") -> float:
        return math.sqrt(
            (self.x - other.x) ** 2 + (self.y - other.y) ** 2 + (self.z - other.z) ** 2
        )

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Node):
            return NotImplemented
        return self.x == other.x and self.y == other.y and self.z == other.z

    def __hash__(self) -> int:
        return hash((self.x, self.y, self.z))


def get_pairings(points: list[Node]) -> list[tuple[float, Node, Node]]:

    pairings = []
    for i in range(0, len(points)):
        p1 = points[i]
        for j in range(i + 1, len(points)):
            p2 = points[j]
            pairings.append((p1.distance(p2), p1, p2))

    pairings.sort(key=lambda x: x[0])

    return pairings


def get_circuits(
    max_connections: int | None, target_circuits: int | None = None
) -> tuple[dict[int, list[Node]], tuple[Node, Node] | None]:
    points = [Node.from_tuple(t) for t in lines]
    next_circuit_value = 1

    connections: set[tuple[Node, Node]] = set()
    last_connection = None

    pairings = get_pairings(points)

    circuit_ids = set([0])

    def condition() -> bool:
        if max_connections is not None:
            return len(connections) < max_connections and len(pairings) > 0

        if target_circuits is not None:
            # Continue until we have exactly target_circuits circuits
            if len(pairings) == 0:
                return False
            set_ids = set(p.circuit for p in points if p.circuit != 0)
            # Start connecting if we have 0 circuits, continue while we have more than target
            if len(set_ids) == 0:
                return True
            return len(set_ids) > target_circuits

        # Continue until all nodes are in the same circuit
        if len(pairings) == 0:
            return False

        set_ids = set(p.circuit for p in points)
        if len(set_ids) == 0:
            return False
        if len(set_ids) == 1:
            if list(set_ids)[0] == 0:
                return True
            return False
        return True

    while condition():
        _, a, b = pairings.pop(0)
        if (a, b) in connections or (b, a) in connections:
            continue

        connections.add((a, b))
        last_connection = (a, b)

        if a.circuit != 0 and b.circuit != 0:
            # Both already in a circuit
            if a.circuit != b.circuit:
                # They were in different circuits, so merge them
                old_circuit = b.circuit  # Save before modifying
                for p in points:
                    if p.circuit == old_circuit:
                        p.circuit = a.circuit
                circuit_ids.discard(old_circuit)
            # else: already in same circuit, no changes needed
            continue

        # One or both not in a circuit
        if a.circuit == 0 and b.circuit == 0:
            # Both not in a circuit, so create a new circuit
            a.circuit = next_circuit_value
            b.circuit = next_circuit_value
            circuit_ids.add(next_circuit_value)
            next_circuit_value += 1
        elif a.circuit != 0 and b.circuit == 0:
            # b not in a circuit, so add it to a's circuit
            b.circuit = a.circuit
        elif a.circuit == 0 and b.circuit != 0:
            # a not in a circuit, so add it to b's circuit
            a.circuit = b.circuit
        else:
            raise ValueError("Unreachable")

    result = {
        p.circuit: [q for q in points if q.circuit == p.circuit]
        for p in points
        if p.circuit != 0
    }
    return result, last_connection


def part1() -> int:
    """Part 1."""

    known_circuits, _ = get_circuits(10 if len(lines) == 20 else 1000, None)
    known_lengths = sorted([len(c) for c in known_circuits.values()], reverse=True)

    return known_lengths[0] * known_lengths[1] * known_lengths[2]


def part2() -> int:
    """Part 2."""

    # Connect until all nodes are in one circuit5
    _, last_connection = get_circuits(None, None)

    if last_connection:
        a, b = last_connection
        return a.x * b.x

    return 0


if __name__ == "__main__":
    print("Part 1:", part1())
    print("Part 2:", part2())
