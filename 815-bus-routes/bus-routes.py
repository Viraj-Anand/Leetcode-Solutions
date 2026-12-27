from collections import defaultdict, deque
from typing import List


class Solution:
    def numBusesToDestination(self, routes: List[List[int]], source: int, target: int) -> int:
        if source == target:
            return 0
        stop_to_buses = defaultdict(list)
        for bus, stops in enumerate(routes):
            for s in stops:
                stop_to_buses[s].append(bus)
        # BFS over buses: each level is one more bus taken
        q = deque([(source, 0)])
        seen_stops = {source}
        seen_buses = set()
        while q:
            stop, taken = q.popleft()
            for bus in stop_to_buses[stop]:
                if bus in seen_buses:
                    continue
                seen_buses.add(bus)
                for nxt in routes[bus]:
                    if nxt == target:
                        return taken + 1
                    if nxt not in seen_stops:
                        seen_stops.add(nxt)
                        q.append((nxt, taken + 1))
        return -1
