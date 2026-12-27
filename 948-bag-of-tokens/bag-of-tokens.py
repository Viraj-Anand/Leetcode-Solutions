from typing import List


class Solution:
    def bagOfTokensScore(self, tokens: List[int], power: int) -> int:
        # Greedy: spend power on the cheapest token, regain it from the dearest.
        tokens = sorted(tokens)
        lo, hi = 0, len(tokens) - 1
        score = best = 0
        while lo <= hi:
            if power >= tokens[lo]:
                power -= tokens[lo]
                lo += 1
                score += 1
                best = max(best, score)
            elif score > 0:
                power += tokens[hi]
                hi -= 1
                score -= 1
            else:
                break
        return best
