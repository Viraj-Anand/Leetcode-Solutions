class Solution:
    def findPoisonedDuration(self, timeSeries: List[int], duration: int) -> int:
        # Each attack adds min(duration, gap to the next attack); the last adds duration.
        total = 0
        for i in range(len(timeSeries) - 1):
            total += min(duration, timeSeries[i + 1] - timeSeries[i])
        return total + (duration if timeSeries else 0)
