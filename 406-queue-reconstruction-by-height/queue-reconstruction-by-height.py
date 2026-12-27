from typing import List


class Solution:
    def reconstructQueue(self, people: List[List[int]]) -> List[List[int]]:
        # Tallest first (ties: fewer people in front first); inserting each person at index k
        # is then safe because everyone already placed is at least as tall.
        res = []
        for h, k in sorted(people, key=lambda p: (-p[0], p[1])):
            res.insert(k, [h, k])
        return res
