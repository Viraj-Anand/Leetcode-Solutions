class MyCalendarTwo:

    def __init__(self):
        self.booked = []
        self.overlaps = []

    def book(self, startTime: int, endTime: int) -> bool:
        # any overlap with an already double-booked range would be a triple booking
        for s, e in self.overlaps:
            if startTime < e and s < endTime:
                return False
        for s, e in self.booked:
            lo, hi = max(s, startTime), min(e, endTime)
            if lo < hi:
                self.overlaps.append((lo, hi))
        self.booked.append((startTime, endTime))
        return True
