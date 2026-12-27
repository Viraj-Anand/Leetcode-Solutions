class Solution:
    def find132pattern(self, nums: List[int]) -> bool:
        # Scan right to left; the stack holds candidate "3"s, third is the best "2" seen so far. O(n).
        third = float("-inf")
        stack = []
        for x in reversed(nums):
            if x < third:
                return True
            while stack and stack[-1] < x:
                third = stack.pop()
            stack.append(x)
        return False
