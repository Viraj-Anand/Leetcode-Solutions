class Solution:
    def poorPigs(self, buckets: int, minutesToDie: int, minutesToTest: int) -> int:
        # Each pig has rounds+1 outcomes (dies in round 1..rounds, or survives), so k pigs distinguish states**k buckets.
        states = minutesToTest // minutesToDie + 1
        pigs = 0
        reach = 1
        while reach < buckets:
            reach *= states
            pigs += 1
        return pigs
