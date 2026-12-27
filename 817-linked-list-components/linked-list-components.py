from typing import List, Optional


class Solution:
    def numComponents(self, head: Optional[ListNode], nums: List[int]) -> int:
        wanted = set(nums)
        count = 0
        in_run = False
        while head:
            if head.val in wanted:
                if not in_run:
                    count += 1  # a new component starts here
                    in_run = True
            else:
                in_run = False
            head = head.next
        return count
