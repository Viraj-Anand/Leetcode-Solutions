from typing import Optional

# Definition for a Node.
# class Node:
#     def __init__(self, val: int = 0, left: 'Node' = None, right: 'Node' = None, next: 'Node' = None):
#         self.val = val
#         self.left = left
#         self.right = right
#         self.next = next
class Solution:
    def connect(self, root: 'Optional[Node]') -> 'Optional[Node]':
        # O(1) extra space: walk each level through its already-linked next
        # pointers and wire up the level below.
        leftmost = root
        while leftmost is not None and leftmost.left is not None:
            cur = leftmost
            while cur is not None:
                cur.left.next = cur.right
                if cur.next is not None:
                    cur.right.next = cur.next.left
                cur = cur.next
            leftmost = leftmost.left
        return root
