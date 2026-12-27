from typing import List


class Solution:
    def powerfulIntegers(self, x: int, y: int, bound: int) -> List[int]:
        def powers(b):
            out = []
            p = 1
            while p < bound:
                out.append(p)
                if b == 1:
                    break
                p *= b
            return out

        px, py = powers(x), powers(y)
        return list({a + b for a in px for b in py if a + b <= bound})
