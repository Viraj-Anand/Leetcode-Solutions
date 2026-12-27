class Solution:
    def threeEqualParts(self, arr: List[int]) -> List[int]:
        n = len(arr)
        ones = [i for i, v in enumerate(arr) if v]
        total = len(ones)
        if total == 0:
            return [0, n - 1]
        if total % 3:
            return [-1, -1]
        k = total // 3
        first, second, third = ones[0], ones[k], ones[2 * k]
        # the third part runs from its first 1 to the end; trailing zeros are fixed by it
        length = n - third
        part = arr[third:]
        if arr[first:first + length] != part or arr[second:second + length] != part:
            return [-1, -1]
        if first + length > second or second + length > third:
            return [-1, -1]
        return [first + length - 1, second + length]
