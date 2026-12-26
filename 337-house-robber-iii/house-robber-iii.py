from typing import Optional


class Solution:
    def rob(self, root: Optional[TreeNode]) -> int:
        # Iterative post-order so deep (skewed) trees do not hit the recursion limit.
        if root is None:
            return 0
        best = {}  # node -> (rob this node, skip this node)
        stack = [(root, False)]
        while stack:
            node, done = stack.pop()
            if node is None:
                continue
            if not done:
                stack.append((node, True))
                stack.append((node.left, False))
                stack.append((node.right, False))
                continue
            lr, ls = best.get(node.left, (0, 0))
            rr, rs = best.get(node.right, (0, 0))
            best[node] = (node.val + ls + rs, max(lr, ls) + max(rr, rs))
        return max(best[root])
