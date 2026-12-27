class Solution:
    def intersectionSizeTwo(self, intervals: List[List[int]]) -> int:
        # sort by end ascending, start descending; keep the two largest chosen points
        intervals = sorted(intervals, key=lambda x: (x[1], -x[0]))
        a, b = -1, -1  # a < b are the two largest chosen points
        count = 0
        for s, e in intervals:
            if s > b:
                a, b = e - 1, e
                count += 2
            elif s > a:
                a, b = b, e
                count += 1
        return count
