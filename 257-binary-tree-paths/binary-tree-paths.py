class Solution:
    def binaryTreePaths(self, root: Optional[TreeNode]) -> List[str]:
        res = []

        def go(node, path):
            if node is None:
                return
            path = path + [str(node.val)]
            if node.left is None and node.right is None:
                res.append("->".join(path))
                return
            go(node.left, path)
            go(node.right, path)

        go(root, [])
        return res
