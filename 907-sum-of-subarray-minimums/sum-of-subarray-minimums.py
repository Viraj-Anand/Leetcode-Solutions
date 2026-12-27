class Solution:
    def sumSubarrayMins(self, arr: List[int]) -> int:
        mod = 10 ** 9 + 7
        stack = []  # indices with increasing values
        total = 0
        a = arr + [0]  # sentinel flushes the stack (all values >= 1)
        for i, x in enumerate(a):
            while stack and a[stack[-1]] > x:
                j = stack.pop()
                left = j - (stack[-1] if stack else -1)
                right = i - j
                total += a[j] * left * right
            stack.append(i)
        return total % mod
