class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        # Backtracking: add "(" while opens remain, add ")" only if it closes an open one.
        res = []
        path = []

        def go(opened, closed):
            if len(path) == 2 * n:
                res.append("".join(path))
                return
            if opened < n:
                path.append("(")
                go(opened + 1, closed)
                path.pop()
            if closed < opened:
                path.append(")")
                go(opened, closed + 1)
                path.pop()

        go(0, 0)
        return res
