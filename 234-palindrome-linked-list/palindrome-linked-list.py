# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def isPalindrome(self, head: Optional[ListNode]) -> bool:
        if not head or not head.next:
            return True

        slow=head
        fast=head
        while fast and fast.next:
            slow=slow.next
            fast=fast.next.next

        prev=None
        curr=slow

        while curr:
            forw=curr.next
            curr.next=prev
            prev=curr
            curr=forw

        # Compare the two halves, then reverse the second half back so the
        # caller's list is left exactly as it was.
        result=True
        x=prev
        y=head
        while x:
            if x.val!=y.val:
                result=False
                break
            x=x.next
            y=y.next

        back=None
        curr=prev
        while curr:
            forw=curr.next
            curr.next=back
            back=curr
            curr=forw

        return result

        
        

        