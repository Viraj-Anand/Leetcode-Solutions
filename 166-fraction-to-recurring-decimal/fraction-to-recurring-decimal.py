class Solution:
    def fractionToDecimal(self, numerator: int, denominator: int) -> str:
        if numerator == 0:
            return "0"
        sign = "-" if (numerator < 0) != (denominator < 0) else ""
        num, den = abs(numerator), abs(denominator)
        whole, rem = divmod(num, den)
        if rem == 0:
            return f"{sign}{whole}"
        digits = []
        seen = {}  # remainder -> index in digits where its digit was produced
        while rem and rem not in seen:
            seen[rem] = len(digits)
            rem *= 10
            digits.append(str(rem // den))
            rem %= den
        if rem:
            i = seen[rem]
            frac = "".join(digits[:i]) + "(" + "".join(digits[i:]) + ")"
        else:
            frac = "".join(digits)
        return f"{sign}{whole}.{frac}"
