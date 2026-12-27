class Solution:
    def findContentChildren(self, g: List[int], s: List[int]) -> int:
        # Greedy: sort both, give each cookie (smallest first) to the least greedy unsatisfied child. O(n log n).
        g = sorted(g)
        i = 0
        for cookie in sorted(s):
            if i < len(g) and cookie >= g[i]:
                i += 1
        return i
