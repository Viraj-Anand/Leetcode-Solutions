from typing import Optional


# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def insertionSortList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode(0)
        while head is not None:
            nxt = head.next
            prev = dummy
            while prev.next is not None and prev.next.val <= head.val:
                prev = prev.next
            head.next = prev.next
            prev.next = head
            head = nxt
        return dummy.next
