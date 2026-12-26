class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # Bucket sort by frequency: bucket[f] holds the values that occur f times.
        count = {}
        for x in nums:
            count[x] = count.get(x, 0) + 1
        buckets = [[] for _ in range(len(nums) + 1)]
        for x, f in count.items():
            buckets[f].append(x)
        res = []
        for f in range(len(nums), 0, -1):
            for x in buckets[f]:
                res.append(x)
                if len(res) == k:
                    return res
        return res
