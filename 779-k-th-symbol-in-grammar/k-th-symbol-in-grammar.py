class Solution:
    def kthGrammar(self, n: int, k: int) -> int:
        # Symbol k is the parity of the number of 1 bits in k - 1 (Thue-Morse).
        return bin(k - 1).count("1") & 1
