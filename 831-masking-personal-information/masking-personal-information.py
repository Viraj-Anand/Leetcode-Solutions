class Solution:
    def maskPII(self, s: str) -> str:
        if "@" in s:
            name, domain = s.lower().split("@")
            return name[0] + "*****" + name[-1] + "@" + domain
        digits = [c for c in s if c.isdigit()]
        local = "***-***-" + "".join(digits[-4:])
        if len(digits) > 10:
            return "+" + "*" * (len(digits) - 10) + "-" + local
        return local
