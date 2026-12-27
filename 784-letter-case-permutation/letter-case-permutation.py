class Solution:
    def letterCasePermutation(self, s: str) -> List[str]:
        res = []
        chars = list(s)

        def dfs(i: int) -> None:
            if i == len(chars):
                res.append("".join(chars))
                return
            dfs(i + 1)
            if chars[i].isalpha():
                chars[i] = chars[i].swapcase()
                dfs(i + 1)
                chars[i] = chars[i].swapcase()

        dfs(0)
        return res
