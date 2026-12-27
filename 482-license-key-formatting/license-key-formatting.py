class Solution:
    def licenseKeyFormatting(self, s: str, k: int) -> str:
        chars = s.replace("-", "").upper()
        first = len(chars) % k or k  # leading group may be shorter
        parts = [chars[:first]] if chars else []
        for i in range(first, len(chars), k):
            parts.append(chars[i:i + k])
        return "-".join(parts)
