class Solution:
    def wordSubsets(self, words1: List[str], words2: List[str]) -> List[str]:
        need = [0] * 26
        for w in words2:
            cnt = [0] * 26
            for ch in w:
                cnt[ord(ch) - 97] += 1
            need = [max(a, b) for a, b in zip(need, cnt)]
        res = []
        for w in words1:
            cnt = [0] * 26
            for ch in w:
                cnt[ord(ch) - 97] += 1
            if all(c >= r for c, r in zip(cnt, need)):
                res.append(w)
        return res
