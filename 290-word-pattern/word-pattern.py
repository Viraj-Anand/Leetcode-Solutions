class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        words = s.split()
        if len(words) != len(pattern):
            return False
        char_to_word, word_to_char = {}, {}
        for ch, w in zip(pattern, words):
            if char_to_word.setdefault(ch, w) != w or word_to_char.setdefault(w, ch) != ch:
                return False
        return True
