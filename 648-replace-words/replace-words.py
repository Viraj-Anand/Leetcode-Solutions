from typing import List


class Solution:
    def replaceWords(self, dictionary: List[str], sentence: str) -> str:
        trie = {}
        for root in dictionary:
            node = trie
            for ch in root:
                node = node.setdefault(ch, {})
            node["$"] = root

        def shortest_root(word):
            node = trie
            for ch in word:
                if ch not in node:
                    break
                node = node[ch]
                if "$" in node:
                    return node["$"]
            return word

        return " ".join(shortest_root(w) for w in sentence.split())
