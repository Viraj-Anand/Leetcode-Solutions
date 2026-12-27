from fractions import Fraction


class Solution:
    def isRationalEqual(self, s: str, t: str) -> bool:
        def value(num: str) -> Fraction:
            if "." not in num:
                return Fraction(int(num))
            integer, frac = num.split(".")
            result = Fraction(int(integer))
            repeat = ""
            if "(" in frac:
                frac, repeat = frac[:-1].split("(")
            if frac:
                result += Fraction(int(frac), 10 ** len(frac))
            if repeat:
                # 0.(r) with r of length m equals r / (10^m - 1), shifted past
                # the non-repeating digits.
                result += (Fraction(int(repeat), 10 ** len(repeat) - 1)
                           / 10 ** len(frac))
            return result

        return value(s) == value(t)
