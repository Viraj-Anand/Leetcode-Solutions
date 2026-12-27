from collections import deque


class Solution:
    def distanceK(self, root: TreeNode, target: TreeNode, k: int) -> List[int]:
        # Record parents, then BFS outward from target over the undirected tree.
        parent = {root: None}
        stack = [root]
        while stack:
            node = stack.pop()
            for child in (node.left, node.right):
                if child is not None:
                    parent[child] = node
                    stack.append(child)
        seen = {target}
        level = deque([target])
        for _ in range(k):
            for _ in range(len(level)):
                node = level.popleft()
                for nxt in (node.left, node.right, parent[node]):
                    if nxt is not None and nxt not in seen:
                        seen.add(nxt)
                        level.append(nxt)
        return [node.val for node in level]
