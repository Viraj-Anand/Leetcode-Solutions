import bisect


class ExamRoom:
    def __init__(self, n: int):
        self.n = n
        self.seats = []  # sorted occupied positions

    def seat(self) -> int:
        # Scan the gaps: before the first student, between neighbours, after the last. O(k) per call.
        if not self.seats:
            pos = 0
        else:
            best_d, pos = self.seats[0], 0
            for a, b in zip(self.seats, self.seats[1:]):
                d = (b - a) // 2
                if d > best_d:
                    best_d, pos = d, a + d
            if self.n - 1 - self.seats[-1] > best_d:
                pos = self.n - 1
        bisect.insort(self.seats, pos)
        return pos

    def leave(self, p: int) -> None:
        self.seats.pop(bisect.bisect_left(self.seats, p))
