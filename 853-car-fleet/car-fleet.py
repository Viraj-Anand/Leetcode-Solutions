class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        # Process cars nearest the target first; a car that needs longer than the fleet ahead starts a new fleet.
        # Times are compared as exact fractions of (distance, speed) pairs to avoid float error. O(n log n).
        fleets = 0
        lead_dist, lead_speed = 0, 1  # time 0: nothing ahead yet
        for pos, spd in sorted(zip(position, speed), reverse=True):
            dist = target - pos
            # dist / spd > lead_dist / lead_speed
            if dist * lead_speed > lead_dist * spd:
                fleets += 1
                lead_dist, lead_speed = dist, spd
        return fleets
