from typing import List


class Solution:
    def pancakeSort(self, arr: List[int]) -> List[int]:
        arr = list(arr)
        flips = []
        for size in range(len(arr), 1, -1):
            idx = arr.index(size)  # values are a permutation of 1..n
            if idx == size - 1:
                continue
            if idx:
                flips.append(idx + 1)
                arr[: idx + 1] = arr[: idx + 1][::-1]
            flips.append(size)
            arr[:size] = arr[:size][::-1]
        return flips
