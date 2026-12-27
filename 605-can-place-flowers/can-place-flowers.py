class Solution:
    def canPlaceFlowers(self, flowerbed: List[int], n: int) -> bool:
        # Greedily plant at every plot whose neighbours (or the bed's edges) are empty.
        bed = list(flowerbed)
        m = len(bed)
        for i in range(m):
            if n <= 0:
                break
            if bed[i] == 0 and (i == 0 or bed[i - 1] == 0) and (i == m - 1 or bed[i + 1] == 0):
                bed[i] = 1
                n -= 1
        return n <= 0
