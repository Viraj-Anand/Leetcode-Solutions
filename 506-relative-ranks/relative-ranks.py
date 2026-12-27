class Solution:
    def findRelativeRanks(self, score: List[int]) -> List[str]:
        medals = ["Gold Medal", "Silver Medal", "Bronze Medal"]
        order = sorted(range(len(score)), key=lambda i: -score[i])
        out = [""] * len(score)
        for rank, i in enumerate(order):
            out[i] = medals[rank] if rank < 3 else str(rank + 1)
        return out
