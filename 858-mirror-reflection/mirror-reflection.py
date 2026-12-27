from math import gcd


class Solution:
    def mirrorReflection(self, p: int, q: int) -> int:
        # Unfold the room: after dividing out the gcd, p' is the number of room-widths and q' the number of
        # room-heights the ray travels before hitting a corner; their parities pick the receptor.
        g = gcd(p, q)
        p, q = p // g, q // g
        if p % 2 == 0:
            return 2
        return 1 if q % 2 == 1 else 0
