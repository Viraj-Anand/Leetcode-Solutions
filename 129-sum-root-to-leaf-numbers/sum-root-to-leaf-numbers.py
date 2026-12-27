class Solution:
    def sumNumbers(self, root: Optional[TreeNode]) -> int:
        total = 0
        stack = [(root, 0)]
        while stack:
            node, acc = stack.pop()
            if node is None:
                continue
            acc = acc * 10 + node.val
            if node.left is None and node.right is None:
                total += acc
            else:
                stack.append((node.left, acc))
                stack.append((node.right, acc))
        return total
