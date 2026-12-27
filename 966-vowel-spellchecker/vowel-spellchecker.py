from typing import List


class Solution:
    def spellchecker(self, wordlist: List[str], queries: List[str]) -> List[str]:
        def devowel(w):
            return "".join("*" if c in "aeiou" else c for c in w.lower())

        exact = set(wordlist)
        case = {}
        vowel = {}
        for w in wordlist:  # setdefault keeps the first match in wordlist order
            case.setdefault(w.lower(), w)
            vowel.setdefault(devowel(w), w)
        out = []
        for q in queries:
            if q in exact:
                out.append(q)
            elif q.lower() in case:
                out.append(case[q.lower()])
            else:
                out.append(vowel.get(devowel(q), ""))
        return out
