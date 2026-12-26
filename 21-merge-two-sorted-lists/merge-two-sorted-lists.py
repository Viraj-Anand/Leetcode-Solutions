from typing import Optional

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        # Splice nodes onto a dummy head: O(m+n) time, O(1) space, stable.
        dummy = tail = ListNode()
        while list1 is not None and list2 is not None:
            if list2.val < list1.val:
                tail.next, list2 = list2, list2.next
            else:
                tail.next, list1 = list1, list1.next
            tail = tail.next
        tail.next = list1 if list1 is not None else list2
        return dummy.next
