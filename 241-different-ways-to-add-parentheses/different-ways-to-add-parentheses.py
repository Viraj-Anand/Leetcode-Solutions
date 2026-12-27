class Solution:
    def diffWaysToCompute(self, expression: str) -> List[int]:
        memo = {}

        def solve(s):
            if s in memo:
                return memo[s]
            res = []
            for i, c in enumerate(s):
                if c in "+-*":
                    for a in solve(s[:i]):
                        for b in solve(s[i + 1:]):
                            res.append(a + b if c == "+" else a - b if c == "-" else a * b)
            if not res:  # no operator: a plain number
                res = [int(s)]
            memo[s] = res
            return res

        return solve(expression)
