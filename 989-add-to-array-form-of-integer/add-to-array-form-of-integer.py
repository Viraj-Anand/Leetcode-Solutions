from typing import List


class Solution:
    def addToArrayForm(self, num: List[int], k: int) -> List[int]:
        res = []
        i = len(num) - 1
        carry = k  # fold k into the carry so its digits are consumed as we go
        while i >= 0 or carry:
            if i >= 0:
                carry += num[i]
                i -= 1
            carry, digit = divmod(carry, 10)
            res.append(digit)
        res.reverse()
        return res or [0]  # num == [0] and k == 0 yields no digits above
