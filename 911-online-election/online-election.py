from bisect import bisect_right


class TopVotedCandidate:

    def __init__(self, persons: List[int], times: List[int]):
        self.times = times
        self.leaders = []
        counts = {}
        lead = -1
        for p in persons:
            counts[p] = counts.get(p, 0) + 1
            # ties go to the most recent vote
            if lead == -1 or counts[p] >= counts[lead]:
                lead = p
            self.leaders.append(lead)

    def q(self, t: int) -> int:
        return self.leaders[bisect_right(self.times, t) - 1]
