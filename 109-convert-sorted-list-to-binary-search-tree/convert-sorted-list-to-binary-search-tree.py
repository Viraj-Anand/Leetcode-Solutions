from typing import Optional

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def sortedListToBST(self, head: Optional[ListNode]) -> Optional[TreeNode]:
        # O(n) in-order construction: build the left subtree first, so the list
        # pointer sits on the root when the recursion returns.
        n = 0
        cur = head
        while cur is not None:
            n += 1
            cur = cur.next

        node = head

        def build(size: int) -> Optional[TreeNode]:
            nonlocal node
            if size <= 0:
                return None
            left = build(size // 2)
            root = TreeNode(node.val)
            node = node.next
            root.left = left
            root.right = build(size - size // 2 - 1)
            return root

        return build(n)
