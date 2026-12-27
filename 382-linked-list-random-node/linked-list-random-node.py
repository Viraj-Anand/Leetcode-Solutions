import random
from typing import Optional


class Solution:

    def __init__(self, head: Optional[ListNode]):
        self.head = head

    def getRandom(self) -> int:
        # reservoir sampling (k=1): the i-th node replaces the pick with probability 1/i
        pick = None
        node, i = self.head, 0
        while node:
            i += 1
            if random.randrange(i) == 0:
                pick = node.val
            node = node.next
        return pick


# Your Solution object will be instantiated and called as such:
# obj = Solution(head)
# param_1 = obj.getRandom()
