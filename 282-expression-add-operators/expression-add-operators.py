from typing import List


class Solution:
    def addOperators(self, num: str, target: int) -> List[str]:
        res = []
        n = len(num)

        def dfs(i, expr, value, last):
            # value = value of expr so far; last = the last multiplicative term (to undo on '*')
            if i == n:
                if value == target:
                    res.append(expr)
                return
            for j in range(i, n):
                if j > i and num[i] == "0":
                    break  # no leading zeros in an operand
                s = num[i:j + 1]
                cur = int(s)
                if i == 0:
                    dfs(j + 1, s, cur, cur)
                else:
                    dfs(j + 1, expr + "+" + s, value + cur, cur)
                    dfs(j + 1, expr + "-" + s, value - cur, -cur)
                    dfs(j + 1, expr + "*" + s, value - last + last * cur, last * cur)

        dfs(0, "", 0, 0)
        return res
