class Solution:
    def increasingTriplet(self, nums: List[int]) -> bool:
        # first < second are the smallest ends of increasing runs of length 1 and 2.
        first = second = float("inf")
        for n in nums:
            if n <= first:
                first = n
            elif n <= second:
                second = n
            else:
                return True
        return False
