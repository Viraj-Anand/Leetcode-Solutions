import heapq


class Solution:
    def mincostToHireWorkers(self, quality: List[int], wage: List[int], k: int) -> float:
        # Paid at the max wage/quality ratio in the group; sweep ratios ascending and keep the k smallest qualities.
        workers = sorted(zip(quality, wage), key=lambda w: w[1] / w[0])
        heap = []  # max-heap (negated) of qualities
        total_q = 0
        best = float("inf")
        for q, w in workers:
            heapq.heappush(heap, -q)
            total_q += q
            if len(heap) > k:
                total_q += heapq.heappop(heap)
            if len(heap) == k:
                best = min(best, total_q * w / q)
        return best
