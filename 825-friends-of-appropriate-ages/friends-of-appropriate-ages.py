class Solution:
    def numFriendRequests(self, ages: List[int]) -> int:
        count = [0] * 121
        for a in ages:
            count[a] += 1
        total = 0
        for x in range(1, 121):
            if not count[x]:
                continue
            for y in range(1, x + 1):  # y > x is never allowed; y > 100 > x is covered by it
                if y <= 0.5 * x + 7:
                    continue
                total += count[x] * (count[y] - (1 if x == y else 0))
        return total
