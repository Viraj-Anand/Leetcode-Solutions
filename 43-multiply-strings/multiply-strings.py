class Solution:
    def multiply(self, num1: str, num2: str) -> str:
        # Grade-school multiplication into a digit array: O(m*n) time, no int() on the whole inputs.
        if num1 == "0" or num2 == "0":
            return "0"

        m, n = len(num1), len(num2)
        digits = [0] * (m + n)
        for i in range(m - 1, -1, -1):
            a = ord(num1[i]) - 48
            for j in range(n - 1, -1, -1):
                total = digits[i + j + 1] + a * (ord(num2[j]) - 48)
                digits[i + j + 1] = total % 10
                digits[i + j] += total // 10  # carry into the next higher position

        start = 0
        while digits[start] == 0:
            start += 1
        return "".join(map(str, digits[start:]))
