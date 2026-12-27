import heapq
from typing import List


class Solution:
    def scheduleCourse(self, courses: List[List[int]]) -> int:
        taken = []  # max-heap (negated) of durations taken
        time = 0
        for duration, last_day in sorted(courses, key=lambda c: c[1]):
            heapq.heappush(taken, -duration)
            time += duration
            if time > last_day:
                time += heapq.heappop(taken)  # drop the longest course
        return len(taken)
