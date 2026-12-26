from typing import List

class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        # Treat nums as a linked list i -> nums[i]; the duplicate is the cycle entry (Floyd).
        # O(n) time, O(1) space, array not modified.
        slow = fast = nums[0]
        while True:
            slow = nums[slow]
            fast = nums[nums[fast]]
            if slow == fast:
                break
        slow = nums[0]
        while slow != fast:
            slow = nums[slow]
            fast = nums[fast]
        return slow
