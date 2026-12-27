class Solution:
    def repeatedStringMatch(self, a: str, b: str) -> int:
        # b must fit inside ceil(len(b)/len(a)) copies, or one more when it straddles the ends.
        times = -(-len(b) // len(a))
        for t in (times, times + 1):
            if b in a * t:
                return t
        return -1
