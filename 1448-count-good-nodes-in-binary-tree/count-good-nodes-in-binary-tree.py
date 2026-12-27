class Solution:
    def goodNodes(self, root: Optional[TreeNode]) -> int:
        # iterative DFS carrying the max value seen on the path from the root
        count = 0
        stack = [(root, root.val)] if root else []
        while stack:
            node, mx = stack.pop()
            if node.val >= mx:
                count += 1
            mx = max(mx, node.val)
            if node.left:
                stack.append((node.left, mx))
            if node.right:
                stack.append((node.right, mx))
        return count
