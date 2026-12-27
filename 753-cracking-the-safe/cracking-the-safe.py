class Solution:
    def crackSafe(self, n: int, k: int) -> str:
        # De Bruijn sequence: Eulerian circuit over (n-1)-digit nodes, each edge adds one digit.
        if n == 1:
            return "".join(str(d) for d in range(k))
        seen = set()
        out = []
        start = "0" * (n - 1)

        # iterative Hierholzer to avoid recursion limits
        stack = [start]
        edge_stack = []
        nxt_digit = {}
        while stack:
            node = stack[-1]
            d = nxt_digit.get(node, k - 1)
            while d >= 0 and node + str(d) in seen:
                d -= 1
            if d < 0:
                stack.pop()
                if edge_stack:
                    out.append(edge_stack.pop())
                continue
            nxt_digit[node] = d - 1
            seen.add(node + str(d))
            stack.append((node + str(d))[1:])
            edge_stack.append(str(d))
        return start + "".join(reversed(out))
