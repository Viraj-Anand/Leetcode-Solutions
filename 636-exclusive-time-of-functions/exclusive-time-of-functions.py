from typing import List


class Solution:
    def exclusiveTime(self, n: int, logs: List[str]) -> List[int]:
        res = [0] * n
        stack = []  # ids of running functions
        prev = 0    # time of the previous event
        for log in logs:
            fid, kind, ts = log.split(":")
            fid, ts = int(fid), int(ts)
            if kind == "start":
                if stack:
                    res[stack[-1]] += ts - prev
                stack.append(fid)
                prev = ts
            else:
                res[stack.pop()] += ts - prev + 1  # end is inclusive
                prev = ts + 1
        return res
