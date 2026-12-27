from typing import List


class Solution:
    def maxDistToClosest(self, seats: List[int]) -> int:
        people = [i for i, s in enumerate(seats) if s]
        best = max(people[0], len(seats) - 1 - people[-1])  # edge runs
        for a, b in zip(people, people[1:]):
            best = max(best, (b - a) // 2)  # middle gaps
        return best
