class Solution:
    def convertToBase7(self, num: int) -> str:
        if num == 0:
            return "0"
        sign = "-" if num < 0 else ""
        num = abs(num)
        digits = []
        while num:
            num, r = divmod(num, 7)
            digits.append(str(r))
        return sign + "".join(reversed(digits))
