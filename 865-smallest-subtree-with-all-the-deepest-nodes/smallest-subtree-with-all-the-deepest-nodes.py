class Solution:
    def subtreeWithAllDeepest(self, root: TreeNode) -> TreeNode:
        # Post-order (iterative) computing (depth, answer) per node.
        res = {None: (0, None)}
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
            ld, ln = res[node.left]
            rd, rn = res[node.right]
            if ld > rd:
                res[node] = (ld + 1, ln)
            elif rd > ld:
                res[node] = (rd + 1, rn)
            else:
                res[node] = (ld + 1, node)
        return res[root][1]
