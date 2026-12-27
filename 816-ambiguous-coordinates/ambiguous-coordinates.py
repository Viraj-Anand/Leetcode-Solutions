from typing import List


class Solution:
    def ambiguousCoordinates(self, s: str) -> List[str]:
        digits = s[1:-1]

        def numbers(p: str) -> List[str]:
            out = []
            for i in range(1, len(p) + 1):
                whole, frac = p[:i], p[i:]
                if len(whole) > 1 and whole[0] == "0":
                    continue  # leading zero
                if frac.endswith("0"):
                    continue  # trailing zero (also rejects "0.0")
                out.append(whole + "." + frac if frac else whole)
            return out

        res = []
        for cut in range(1, len(digits)):
            lefts = numbers(digits[:cut])
            if not lefts:
                continue
            for a in lefts:
                for b in numbers(digits[cut:]):
                    res.append(f"({a}, {b})")
        return res
