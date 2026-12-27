from typing import List


class WordFilter:
    def __init__(self, words: List[str]):
        # every "suffix#prefix" combination of each word -> its largest index (later words overwrite earlier ones)
        self.index = {}
        for i, w in enumerate(words):
            for a in range(len(w) + 1):
                suffix = w[a:]
                for b in range(1, len(w) + 1):
                    self.index[suffix + "#" + w[:b]] = i

    def f(self, pref: str, suff: str) -> int:
        return self.index.get(suff + "#" + pref, -1)
