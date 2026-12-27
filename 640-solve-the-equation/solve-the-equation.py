import re


class Solution:
    def solveEquation(self, equation: str) -> str:
        def parse(side):
            coef = const = 0
            for sign, num, x in re.findall(r"([+-]?)(\d*)(x?)", side):
                if not sign and not num and not x:
                    continue
                s = -1 if sign == "-" else 1
                if x:
                    coef += s * (int(num) if num else 1)
                else:
                    const += s * int(num)
            return coef, const

        left, right = equation.split("=")
        a1, b1 = parse(left)
        a2, b2 = parse(right)
        a, b = a1 - a2, b2 - b1  # a * x = b
        if a == 0:
            return "Infinite solutions" if b == 0 else "No solution"
        return f"x={b // a}"
