class Solution:
    def shortestToChar(self, s: str, c: str) -> List[int]:
        n = len(s)
        ans = [n] * n
        prev = -n
        for i in range(n):  # distance to the closest c on the left
            if s[i] == c:
                prev = i
            ans[i] = i - prev
        prev = 2 * n
        for i in range(n - 1, -1, -1):  # then the closest c on the right
            if s[i] == c:
                prev = i
            ans[i] = min(ans[i], prev - i)
        return ans
