class Solution:
    def movesToStamp(self, stamp: str, target: str) -> List[int]:
        m, n = len(stamp), len(target)
        t = list(target)
        res = []
        total = 0  # letters already turned into '?'

        def can_unstamp(i):
            changed = False
            for j in range(m):
                if t[i + j] == '?':
                    continue
                if t[i + j] != stamp[j]:
                    return False
                changed = True
            return changed

        while total < n:
            progress = False
            for i in range(n - m + 1):
                if can_unstamp(i):
                    for j in range(m):
                        if t[i + j] != '?':
                            t[i + j] = '?'
                            total += 1
                    res.append(i)
                    progress = True
            if not progress:
                return []
        return res[::-1]
