# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Codec:
    # Preorder values joined by spaces. A BST is fully determined by its preorder, so no null
    # markers are needed: rebuild with value bounds. Iterative, so deep (skewed) trees are safe.

    def serialize(self, root: TreeNode) -> str:
        """Encodes a tree to a single string."""
        out = []
        stack = [root] if root else []
        while stack:
            node = stack.pop()
            out.append(str(node.val))
            if node.right:
                stack.append(node.right)
            if node.left:
                stack.append(node.left)
        return " ".join(out)

    def deserialize(self, data: str) -> TreeNode:
        """Decodes your encoded data to tree."""
        if not data:
            return None
        vals = [int(x) for x in data.split()]
        root = TreeNode(vals[0])
        # stack of nodes whose right subtree is still open; the top is the closest ancestor
        stack = [root]
        for v in vals[1:]:
            node = TreeNode(v)
            parent = None
            while stack and stack[-1].val < v:
                parent = stack.pop()
            if parent is not None:
                parent.right = node
            else:
                stack[-1].left = node
            stack.append(node)
        return root

# Your Codec object will be instantiated and called as such:
# ser = Codec()
# deser = Codec()
# tree = ser.serialize(root)
# ans = deser.deserialize(tree)
# return ans
