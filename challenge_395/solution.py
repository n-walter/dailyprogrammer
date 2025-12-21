from typing import List


def nonogramrow(row: List[int]):
    return [
        len(segment)
        for segment in "".join([str(c) for c in row]).split("0")
        if len(segment) > 0
    ]
