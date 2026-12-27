from collections import defaultdict
from typing import List


class Solution:
    def findLadders(self, beginWord: str, endWord: str, wordList: List[str]) -> List[List[str]]:
        words = set(wordList)
        if endWord not in words:
            return []
        # BFS by levels, recording every parent that reaches a word on its shortest level.
        parents = defaultdict(list)
        level = {beginWord}
        found = False
        words.discard(beginWord)
        while level and not found:
            words -= level
            nxt = defaultdict(list)
            for w in level:
                for i in range(len(w)):
                    for c in "abcdefghijklmnopqrstuvwxyz":
                        cand = w[:i] + c + w[i + 1:]
                        if cand in words:
                            nxt[cand].append(w)
            for cand, ps in nxt.items():
                parents[cand].extend(ps)
            if endWord in nxt:
                found = True
            level = set(nxt)
        if not found:
            return []
        # Walk back from endWord through the parent links.
        res = []
        path = [endWord]

        def dfs(word):
            if word == beginWord:
                res.append(path[::-1])
                return
            for p in parents[word]:
                path.append(p)
                dfs(p)
                path.pop()

        dfs(endWord)
        return res
