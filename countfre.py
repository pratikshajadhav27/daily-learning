from typing import List


def countFrequency(arr: List[int]) -> List[int]:
    freq = [0] * 101
    for x in arr:
        idx = x - 900
        freq[idx] += 1
    return freq