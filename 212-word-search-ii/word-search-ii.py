from typing import List


class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        # Build a trie of all words; a node's "word" key marks the end of a word.
        root = {}
        for w in set(words):
            node = root
            for ch in w:
                node = node.setdefault(ch, {})
            node["word"] = w

        m, n = len(board), len(board[0]) if board else 0
        found = []

        def dfs(r, c, parent):
            ch = board[r][c]
            node = parent[ch]
            if "word" in node:
                found.append(node.pop("word"))  # pop so it is reported once
            board[r][c] = "#"  # mark as used on the current path
            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nr, nc = r + dr, c + dc
                if 0 <= nr < m and 0 <= nc < n and board[nr][nc] in node:
                    dfs(nr, nc, node)
            board[r][c] = ch
            if not node:  # prune exhausted branches
                del parent[ch]

        for r in range(m):
            for c in range(n):
                if board[r][c] in root:
                    dfs(r, c, root)
        return found
