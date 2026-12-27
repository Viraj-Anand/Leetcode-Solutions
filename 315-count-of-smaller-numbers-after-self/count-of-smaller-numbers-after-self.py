class Solution:
    def countSmaller(self, nums: List[int]) -> List[int]:
        # Fenwick tree over value ranks, scanning right to left
        ranks = {v: i + 1 for i, v in enumerate(sorted(set(nums)))}
        size = len(ranks)
        tree = [0] * (size + 1)
        res = [0] * len(nums)
        for i in range(len(nums) - 1, -1, -1):
            r = ranks[nums[i]] - 1
            s = 0
            while r > 0:
                s += tree[r]
                r -= r & -r
            res[i] = s
            r = ranks[nums[i]]
            while r <= size:
                tree[r] += 1
                r += r & -r
        return res
