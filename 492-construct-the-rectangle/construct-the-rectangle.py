class Solution:
    def constructRectangle(self, area: int) -> List[int]:
        # The width is the largest divisor not exceeding sqrt(area).
        w = int(area ** 0.5)
        while w * w > area:
            w -= 1
        while (w + 1) * (w + 1) <= area:
            w += 1
        while area % w:
            w -= 1
        return [area // w, w]
