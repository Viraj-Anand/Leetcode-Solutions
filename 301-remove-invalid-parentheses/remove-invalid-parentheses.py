class Solution:
    def removeInvalidParentheses(self, s: str) -> List[str]:
        # count the minimum '(' and ')' that must be removed
        left = right = 0
        for c in s:
            if c == '(':
                left += 1
            elif c == ')':
                if left:
                    left -= 1
                else:
                    right += 1

        res = set()
        path = []

        def dfs(i, l, r, bal):
            if i == len(s):
                if l == 0 and r == 0 and bal == 0:
                    res.add("".join(path))
                return
            c = s[i]
            if c == '(':
                if l > 0:
                    dfs(i + 1, l - 1, r, bal)  # remove it
                path.append(c)
                dfs(i + 1, l, r, bal + 1)
                path.pop()
            elif c == ')':
                if r > 0:
                    dfs(i + 1, l, r - 1, bal)  # remove it
                if bal > 0:
                    path.append(c)
                    dfs(i + 1, l, r, bal - 1)
                    path.pop()
            else:
                path.append(c)
                dfs(i + 1, l, r, bal)
                path.pop()

        dfs(0, left, right, 0)
        return list(res)
