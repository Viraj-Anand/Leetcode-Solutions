from collections import Counter


class Solution:
    def numRabbits(self, answers: List[int]) -> int:
        # Rabbits answering x share a color in groups of x + 1.
        total = 0
        for x, cnt in Counter(answers).items():
            groups = -(-cnt // (x + 1))
            total += groups * (x + 1)
        return total
