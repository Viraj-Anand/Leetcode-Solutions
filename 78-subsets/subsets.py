class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        # Backtracking: every node of the decision tree is a subset; extend with later elements only.
        res = []
        path = []

        def go(start):
            res.append(path[:])
            for i in range(start, len(nums)):
                path.append(nums[i])
                go(i + 1)
                path.pop()

        go(0)
        return res
