class Solution:
    def detectCapitalUse(self, word: str) -> bool:
        # all upper, all lower, or only the first letter upper (str.istitle is not
        # used: it also rejects nothing relevant here but is wrong for non-letters)
        return word.isupper() or word.islower() or (word[:1].isupper() and word[1:].islower())
