from typing import Any, Iterable

from .grids import *
from .grouping import *
from .input import *
from .maths import *
from .points import *
from .strings import *


def is_int(value: Any) -> bool:
    try:
        int(value)
        return True
    except ValueError:
        return False


def get_positions(input_list: list[Any], value: Any) -> list[int]:
    positions: list[int] = []
    for index, input_value in enumerate(input_list):
        if input_value == value:
            positions.append(index)
    return positions


def find_locations(input_list: list[Any], value: list[Any]) -> list[int]:
    locations: list[int] = []
    for start_index in range(0, len(input_list) - len(value) + 1):
        input_range = input_list[start_index : start_index + len(value)]
        if value == input_range:
            locations.append(start_index)
    return locations


def product(iterable: Iterable[int | float]) -> int | float:
    value = 1
    for i in iterable:
        value = value * i
    return value


def transpose(values: list[list[Any]]) -> list[list[Any]]:
    return list(map(list, zip(*values)))
