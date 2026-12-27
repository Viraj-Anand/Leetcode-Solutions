class Solution:
    def trailingZeroes(self, n: int) -> int:
        # zeros = number of factors of 5 in n!
        count = 0
        while n:
            n //= 5
            count += n
        return count
