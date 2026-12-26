class Solution:
    def isHappy(self, n: int) -> bool:
        def step(x):
            total = 0
            while x:
                x, d = divmod(x, 10)
                total += d * d
            return total

        # Floyd cycle detection: the sequence either reaches 1 or loops.
        slow, fast = n, step(n)
        while fast != 1 and slow != fast:
            slow = step(slow)
            fast = step(step(fast))
        return fast == 1
