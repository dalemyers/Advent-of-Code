import os


def read_file(path: str) -> str:
    base_path = os.path.dirname(__file__)
    aoc_path = os.path.abspath(os.path.join(base_path, ".."))
    with open(os.path.join(aoc_path, path), encoding="utf-8") as input_file:
        return input_file.read()


def read_file_lines(path, strip: bool = True):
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

    output = []

    for line in input_data:
        output_line = []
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

    chunks = []
    chunk = []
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


def read_2d_coordinates(path: str) -> list[complex]:
    base_path = os.path.dirname(__file__)
    aoc_path = os.path.abspath(os.path.join(base_path, ".."))
    with open(os.path.join(aoc_path, path), encoding="utf-8") as f:
        input_data = f.readlines()

    coordinates = []
    for y, line in enumerate(input_data):
        for x, char in enumerate(line.strip()):
            if char == "#":
                coordinates.append(complex(x, y))

    return coordinates
