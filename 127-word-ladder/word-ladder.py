from collections import defaultdict, deque


class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        words = set(wordList)
        if endWord not in words:
            return 0
        buckets = defaultdict(list)
        for w in words | {beginWord}:
            for i in range(len(w)):
                buckets[w[:i] + "*" + w[i + 1:]].append(w)
        seen = {beginWord}
        queue = deque([(beginWord, 1)])
        while queue:
            word, steps = queue.popleft()
            if word == endWord:
                return steps
            for i in range(len(word)):
                key = word[:i] + "*" + word[i + 1:]
                for nxt in buckets[key]:
                    if nxt not in seen:
                        seen.add(nxt)
                        queue.append((nxt, steps + 1))
                buckets[key] = []  # each bucket only needs to be expanded once
        return 0
