# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def partition(self, head: Optional[ListNode], x: int) -> Optional[ListNode]:
        # Two stable chains (< x and >= x), then join them. O(n), O(1) extra.
        small_head, big_head = ListNode(), ListNode()
        small, big = small_head, big_head
        while head:
            if head.val < x:
                small.next = head
                small = head
            else:
                big.next = head
                big = head
            head = head.next
        big.next = None
        small.next = big_head.next
        return small_head.next
