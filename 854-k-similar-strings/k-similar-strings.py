from collections import deque


class Solution:
    def kSimilarity(self, s1: str, s2: str) -> int:
        # BFS over strings; each step fixes the first mismatched position by swapping in a matching character.
        if s1 == s2:
            return 0
        n = len(s1)
        seen = {s1}
        q = deque([(s1, 0)])
        while q:
            cur, d = q.popleft()
            i = 0
            while cur[i] == s2[i]:
                i += 1
            for j in range(i + 1, n):
                # only swap in a character that fixes position i and is not already in place
                if cur[j] == s2[i] and cur[j] != s2[j]:
                    nxt = list(cur)
                    nxt[i], nxt[j] = nxt[j], nxt[i]
                    nxt = "".join(nxt)
                    if nxt == s2:
                        return d + 1
                    if nxt not in seen:
                        seen.add(nxt)
                        q.append((nxt, d + 1))
        return -1
