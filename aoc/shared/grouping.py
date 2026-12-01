from typing import Iterable, TypeVar

T = TypeVar("T")


def group_into(size: int, it: Iterable[T]) -> list[list[T]]:
    output: list[list[T]] = []
    chunk: list[T] = []
    for item in it:
        chunk.append(item)
        if len(chunk) == size:
            output.append(chunk)
            chunk = []

    if len(chunk) > 0:
        output.append(chunk)

    return output
