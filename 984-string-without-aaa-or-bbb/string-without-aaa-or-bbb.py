class Solution:
    def strWithout3a3b(self, a: int, b: int) -> str:
        res = []
        while a or b:
            # Write the more plentiful letter unless that would make three in a row.
            if len(res) >= 2 and res[-1] == res[-2]:
                write_a = res[-1] == "b"
            else:
                write_a = a >= b
            if write_a:
                res.append("a")
                a -= 1
            else:
                res.append("b")
                b -= 1
        return "".join(res)
