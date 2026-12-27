class Solution:
    def circularArrayLoop(self, nums: List[int]) -> bool:
        # Slow/fast pointers from every start; visited nodes are zeroed. O(n) time, O(1) space.
        n = len(nums)

        def nxt(i, forward):
            if nums[i] == 0 or (nums[i] > 0) != forward:
                return -1
            j = (i + nums[i]) % n
            if j == i or nums[j] == 0 or (nums[j] > 0) != forward:
                return -1
            return j

        for start in range(n):
            if nums[start] == 0:
                continue
            forward = nums[start] > 0
            slow = fast = start
            while True:
                slow = nxt(slow, forward)
                if slow == -1:
                    break
                fast = nxt(fast, forward)
                if fast == -1:
                    break
                fast = nxt(fast, forward)
                if fast == -1:
                    break
                if slow == fast:
                    return True
            # mark the dead path so it is never walked again
            i = start
            while nums[i] != 0 and (nums[i] > 0) == forward:
                j = (i + nums[i]) % n
                nums[i] = 0
                i = j
        return False
