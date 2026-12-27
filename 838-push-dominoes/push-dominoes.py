class Solution:
    def pushDominoes(self, dominoes: str) -> str:
        # pad with virtual pushes so every '.' run sits between two forces
        s = "L" + dominoes + "R"
        out = []
        prev = 0
        for i in range(1, len(s)):
            if s[i] == ".":
                continue
            gap = i - prev - 1
            if s[prev] == s[i]:
                out.append(s[i] * gap)
            elif s[prev] == "L":  # L ... R: middle stays upright
                out.append("." * gap)
            else:  # R ... L: meet in the middle
                half = gap // 2
                out.append("R" * half + "." * (gap % 2) + "L" * half)
            if i < len(s) - 1:
                out.append(s[i])
            prev = i
        return "".join(out)
