class Solution:
    def calculate(self, s: str) -> int:
        # Keep a running result and the sign of the next number; on "(" push both
        # and start fresh, on ")" fold the inner value back into the outer one.
        stack = []
        result, num, sign = 0, 0, 1
        for ch in s:
            if ch.isdigit():
                num = num * 10 + int(ch)
            elif ch in "+-":
                result += sign * num
                num = 0
                sign = 1 if ch == "+" else -1
            elif ch == "(":
                stack.append(result)
                stack.append(sign)
                result, sign = 0, 1
            elif ch == ")":
                result += sign * num
                num = 0
                result = stack.pop() * result + stack.pop()
        return result + sign * num
