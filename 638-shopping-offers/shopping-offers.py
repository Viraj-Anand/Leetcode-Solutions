from functools import lru_cache
from typing import List


class Solution:
    def shoppingOffers(self, price: List[int], special: List[List[int]], needs: List[int]) -> int:
        n = len(price)

        @lru_cache(maxsize=None)
        def go(state):
            best = sum(p * c for p, c in zip(price, state))
            for offer in special:
                if all(offer[i] <= state[i] for i in range(n)):
                    nxt = tuple(state[i] - offer[i] for i in range(n))
                    best = min(best, offer[n] + go(nxt))
            return best

        return go(tuple(needs))
