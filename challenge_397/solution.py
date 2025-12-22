from typing import List, Tuple

ROMAN_NUMERALS = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}


def parse_simple(roman_number: str) -> int:
    return sum(ROMAN_NUMERALS[c] for c in roman_number)


def _split_segments(roman_number: str) -> List[Tuple[str, int]]:
    segments = []
    start = 0
    end = 0
    while start < len(roman_number):
        while end < len(roman_number) and (roman_number[end] == roman_number[start]):
            end += 1
        segments.append(roman_number[start:end])
        start = end
    return [(seg[0], parse_simple(seg)) for seg in segments]




def parse_subtractive(roman_number: str):
    segments = _split_segments(roman_number)
    sum = 0
    skip_one = False
    for i in range(len(segments)):
        # has this segment been handled as part of a subtraction in the last segment?
        if skip_one:
            skip_one = False
            continue

        # is this the last segment?
        if i == len(segments) -1:
           sum += segments[i][1] 
           break
        
        # should we subtract this segment from the next?
        if ROMAN_NUMERALS[segments[i][0]] < ROMAN_NUMERALS[segments[i+1][0]]:
            sum += segments[i+1][1] - segments[i][1]
            skip_one = True
            continue

        sum += segments[i][1]
    
    return sum
        

def is_less_than(first: str, second: str, parser: str = "simple") -> bool:
    parsers = {"simple": parse_simple}
    return parsers[parser](first) < parsers[parser](second)
