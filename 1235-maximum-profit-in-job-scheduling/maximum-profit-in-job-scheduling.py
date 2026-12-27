from bisect import bisect_right


class Solution:
    def jobScheduling(self, startTime: List[int], endTime: List[int], profit: List[int]) -> int:
        jobs = sorted(zip(endTime, startTime, profit))
        ends = [0]    # job end times in increasing order (0 = no job)
        best = [0]    # best[i] = max profit using jobs finishing by ends[i]
        for e, s, p in jobs:
            # last finished job that ends no later than this job starts
            i = bisect_right(ends, s) - 1
            cand = best[i] + p
            if cand > best[-1]:
                ends.append(e)
                best.append(cand)
        return best[-1]
