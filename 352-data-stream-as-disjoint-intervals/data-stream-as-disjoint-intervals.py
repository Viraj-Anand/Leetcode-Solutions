import bisect
from typing import List


class SummaryRanges:

    def __init__(self):
        self.starts = []  # sorted interval starts
        self.ends = []    # ends[i] belongs to starts[i]

    def addNum(self, value: int) -> None:
        i = bisect.bisect_right(self.starts, value)  # first interval starting after value
        if i > 0 and self.ends[i - 1] >= value:
            return  # already covered
        left = i > 0 and self.ends[i - 1] == value - 1
        right = i < len(self.starts) and self.starts[i] == value + 1
        if left and right:  # bridges two intervals
            self.ends[i - 1] = self.ends[i]
            del self.starts[i], self.ends[i]
        elif left:
            self.ends[i - 1] = value
        elif right:
            self.starts[i] = value
        else:
            self.starts.insert(i, value)
            self.ends.insert(i, value)

    def getIntervals(self) -> List[List[int]]:
        return [[s, e] for s, e in zip(self.starts, self.ends)]


# Your SummaryRanges object will be instantiated and called as such:
# obj = SummaryRanges()
# obj.addNum(value)
# param_2 = obj.getIntervals()
