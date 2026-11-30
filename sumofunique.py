from typing import List


def sumOfUnique(nums: List[int]) -> int:
    freq = {}
    for num in nums:
        freq[num] = freq.get(num, 0) + 1

    total = 0
    for num, count in freq.items():
        if count == 1:
            total += num

    return total