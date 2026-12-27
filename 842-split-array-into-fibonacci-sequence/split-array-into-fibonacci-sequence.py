class Solution:
    def splitIntoFibonacci(self, num: str) -> List[int]:
        limit = 2 ** 31 - 1
        n = len(num)
        res = []

        def dfs(i):
            if i == n:
                return len(res) >= 3
            for j in range(i + 1, n + 1):
                if num[i] == "0" and j > i + 1:
                    break  # no leading zeroes
                v = int(num[i:j])
                if v > limit:
                    break
                if len(res) >= 2:
                    s = res[-1] + res[-2]
                    if v > s:
                        break
                    if v < s:
                        continue
                res.append(v)
                if dfs(j):
                    return True
                res.pop()
            return False

        return res if dfs(0) else []
