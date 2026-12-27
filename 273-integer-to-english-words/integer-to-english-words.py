class Solution:
    def numberToWords(self, num: int) -> str:
        if num == 0:
            return "Zero"
        ones = ("One Two Three Four Five Six Seven Eight Nine Ten Eleven Twelve Thirteen Fourteen "
                "Fifteen Sixteen Seventeen Eighteen Nineteen").split()
        tens = "Twenty Thirty Forty Fifty Sixty Seventy Eighty Ninety".split()

        def below_thousand(n):
            words = []
            if n >= 100:
                words += [ones[n // 100 - 1], "Hundred"]
                n %= 100
            if n >= 20:
                words.append(tens[n // 10 - 2])
                n %= 10
            if n:
                words.append(ones[n - 1])
            return words

        words = []
        for unit in ("Billion", "Million", "Thousand", ""):
            size = 10 ** {"Billion": 9, "Million": 6, "Thousand": 3, "": 0}[unit]
            chunk = num // size
            num %= size
            if chunk:
                words += below_thousand(chunk)
                if unit:
                    words.append(unit)
        return " ".join(words)
