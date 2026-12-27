from collections import deque
from typing import Optional


class CBTInserter:

    def __init__(self, root: Optional[TreeNode]):
        self.root = root
        # Nodes that still have a free child slot, in level order.
        self.open = deque()
        q = deque([root])
        while q:
            node = q.popleft()
            if node.left:
                q.append(node.left)
            if node.right:
                q.append(node.right)
            if not node.left or not node.right:
                self.open.append(node)

    def insert(self, val: int) -> int:
        parent = self.open[0]
        node = TreeNode(val)
        if not parent.left:
            parent.left = node
        else:
            parent.right = node
            self.open.popleft()
        self.open.append(node)
        return parent.val

    def get_root(self) -> Optional[TreeNode]:
        return self.root
