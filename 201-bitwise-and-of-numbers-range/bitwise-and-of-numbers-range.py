class Solution:
    def rangeBitwiseAnd(self, left: int, right: int) -> int:
        shift = 0
        while left != right:  # keep only the common binary prefix
            left >>= 1
            right >>= 1
            shift += 1
        return left << shift
