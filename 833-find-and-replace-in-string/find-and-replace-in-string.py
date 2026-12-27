class Solution:
    def findReplaceString(self, s: str, indices: List[int], sources: List[str], targets: List[str]) -> str:
        ops = {}
        for i, src, tgt in zip(indices, sources, targets):
            if s.startswith(src, i):
                ops[i] = (len(src), tgt)
        out = []
        i = 0
        while i < len(s):
            if i in ops:
                length, tgt = ops[i]
                out.append(tgt)
                i += length
            else:
                out.append(s[i])
                i += 1
        return "".join(out)
