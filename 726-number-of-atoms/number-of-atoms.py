from collections import Counter


class Solution:
    def countOfAtoms(self, formula: str) -> str:
        stack = [Counter()]
        i, n = 0, len(formula)

        def number():
            nonlocal i
            j = i
            while i < n and formula[i].isdigit():
                i += 1
            return int(formula[j:i]) if i > j else 1

        while i < n:
            c = formula[i]
            if c == "(":
                stack.append(Counter())
                i += 1
            elif c == ")":
                i += 1
                mult = number()
                top = stack.pop()
                for atom, cnt in top.items():
                    stack[-1][atom] += cnt * mult
            else:
                j = i + 1
                while j < n and formula[j].islower():
                    j += 1
                atom = formula[i:j]
                i = j
                stack[-1][atom] += number()
        return "".join(a + (str(c) if c > 1 else "") for a, c in sorted(stack[0].items()))
