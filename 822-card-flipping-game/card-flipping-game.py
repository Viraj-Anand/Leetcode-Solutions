class Solution:
    def flipgame(self, fronts: List[int], backs: List[int]) -> int:
        # A number on both sides of one card can never be hidden; any other number can.
        bad = {f for f, b in zip(fronts, backs) if f == b}
        good = [x for x in fronts + backs if x not in bad]
        return min(good, default=0)
