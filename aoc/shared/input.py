import os
from typing import Literal, overload


def read_file(path: str) -> str:
    base_path = os.path.dirname(__file__)
    aoc_path = os.path.abspath(os.path.join(base_path, ".."))
    with open(os.path.join(aoc_path, path), encoding="utf-8") as input_file:
        return input_file.read()


def read_file_lines(path: str, strip: bool = True) -> list[str]:
    base_path = os.path.dirname(__file__)
    aoc_path = os.path.abspath(os.path.join(base_path, ".."))
    with open(os.path.join(aoc_path, path), encoding="utf-8") as input_file:
        contents = input_file.readlines()

    if strip:
        return [c.strip() for c in contents]
    else:
        return contents


def read_ints_from_file(path: str) -> list[int]:
    base_path = os.path.dirname(__file__)
    aoc_path = os.path.abspath(os.path.join(base_path, ".."))
    with open(os.path.join(aoc_path, path), encoding="utf-8") as f:
        input_data = f.readlines()
    return list(map(int, input_data))


def read_int_comma_separated_from_file(path: str) -> list[int]:
    input_data = read_file(path).strip()
    return list(map(int, input_data.split(",")))


def read_int_grid_file(path: str, *, spaces: bool = False) -> list[list[int]]:
    base_path = os.path.dirname(__file__)
    aoc_path = os.path.abspath(os.path.join(base_path, ".."))
    with open(os.path.join(aoc_path, path), encoding="utf-8") as f:
        input_data = f.readlines()

    output: list[list[int]] = []

    for line in input_data:
        output_line: list[int] = []
        if spaces:
            sequence = line.strip().split(" ")
        else:
            sequence = line.strip()
        for value in sequence:
            output_line.append(int(value))
        output.append(output_line)

    return output


def read_chunked_ints(path: str) -> list[list[int]]:
    base_path = os.path.dirname(__file__)
    aoc_path = os.path.abspath(os.path.join(base_path, ".."))
    with open(os.path.join(aoc_path, path), encoding="utf-8") as input_file:
        contents = input_file.readlines()

    chunks: list[list[int]] = []
    chunk: list[int] = []
    for line in contents:
        if len(line.strip()) == 0:
            chunks.append(chunk)
            chunk = []
            continue

        chunk.append(int(line))

    return chunks


def read_chunked(path: str) -> list[str]:
    contents = read_file(path)
    return contents.split("\n\n")


def read_nd_coordinates(path: str) -> list[tuple[int, ...]]:
    base_path = os.path.dirname(__file__)
    aoc_path = os.path.abspath(os.path.join(base_path, ".."))
    with open(os.path.join(aoc_path, path), encoding="utf-8") as f:
        input_data = f.readlines()

    coordinates: list[tuple[int, ...]] = []
    for line in input_data:
        value_strs = line.strip().split(",")
        coordinate = tuple(int(v) for v in value_strs)
        coordinates.append(coordinate)

    return coordinates


@overload
def read_xd_coordinates(path: str, x: Literal[2]) -> list[tuple[int, int]]: ...
@overload
def read_xd_coordinates(path: str, x: Literal[3]) -> list[tuple[int, int, int]]: ...
@overload
def read_xd_coordinates(path: str, x: int) -> list[tuple[int, ...]]: ...


def read_xd_coordinates(path: str, x: int) -> list[tuple[int, ...]]:
    coordinates = read_nd_coordinates(path)
    output: list[tuple[int, ...]] = []
    for coord in coordinates:
        if len(coord) != x:
            raise ValueError(f"Expected {x}D coordinates")
        output.append(coord)
    return output


def read_2d_coordinates(path: str) -> list[tuple[int, int]]:
    return read_xd_coordinates(path, 2)


def read_3d_coordinates(path: str) -> list[tuple[int, int, int]]:
    return read_xd_coordinates(path, 3)
