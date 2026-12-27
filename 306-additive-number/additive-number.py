class Solution:
    def isAdditiveNumber(self, num: str) -> bool:
        n = len(num)

        def valid(i, j):
            # first number num[:i], second num[i:j]; no leading zeros
            if num[0] == '0' and i > 1:
                return False
            if num[i] == '0' and j - i > 1:
                return False
            a, b = int(num[:i]), int(num[i:j])
            k = j
            while k < n:
                a, b = b, a + b
                t = str(b)
                if not num.startswith(t, k):
                    return False
                k += len(t)
            return k == n

        for i in range(1, n):
            for j in range(i + 1, n):
                # the third number must fit in the remainder
                if n - j < max(i, j - i):
                    continue
                if valid(i, j):
                    return True
        return False
