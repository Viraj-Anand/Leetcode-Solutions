from typing import Optional

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        """
        Do not return anything, modify head in-place instead.
        """
        if head is None or head.next is None:
            return

        def split(head):
            # Cut the list in two: first half ends at `slow`, second half starts at mid.
            slow = head
            fast = head
            while fast.next is not None and fast.next.next is not None:
                slow = slow.next
                fast = fast.next.next

            mid = slow.next
            slow.next = None
            return mid

        def rev(head):
            prev = None
            curr = head
            while curr is not None:
                forw = curr.next
                curr.next = prev
                prev = curr
                curr = forw
            return prev

        def merge(l1, l2):
            # Interleave l1 and l2, starting with l1. Only the lengths of the
            # two lists can differ, by at most one, so the tails are handled below.
            dummy = ListNode(0)
            curr = dummy
            while l1 is not None and l2 is not None:
                curr.next = l1
                l1 = l1.next
                curr = curr.next
                curr.next = l2
                l2 = l2.next
                curr = curr.next
            curr.next = l1 if l1 is not None else l2
            return dummy.next

        second = rev(split(head))
        merge(head, second)
