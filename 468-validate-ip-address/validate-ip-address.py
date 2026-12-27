class Solution:
    def validIPAddress(self, queryIP: str) -> str:
        if queryIP.count(".") == 3:
            for part in queryIP.split("."):
                if not part or len(part) > 3 or any(c not in "0123456789" for c in part):
                    return "Neither"
                if len(part) > 1 and part[0] == "0":
                    return "Neither"
                if int(part) > 255:
                    return "Neither"
            return "IPv4"
        if queryIP.count(":") == 7:
            hexdigits = "0123456789abcdefABCDEF"
            for part in queryIP.split(":"):
                if not 1 <= len(part) <= 4 or any(c not in hexdigits for c in part):
                    return "Neither"
            return "IPv6"
        return "Neither"
