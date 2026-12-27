class Solution:
    def scoreOfParentheses(self, s: str) -> int:
        # stack[-1] is the score accumulated at the current nesting depth.
        stack = [0]
        for c in s:
            if c == "(":
                stack.append(0)
            else:
                inner = stack.pop()
                stack[-1] += max(2 * inner, 1)
        return stack[0]
