class Solution:
    def getHint(self, secret: str, guess: str) -> str:
        bulls = 0
        sec, gue = [0] * 10, [0] * 10  # digit counts of the non-bull positions
        for s, g in zip(secret, guess):
            if s == g:
                bulls += 1
            else:
                sec[int(s)] += 1
                gue[int(g)] += 1
        cows = sum(min(a, b) for a, b in zip(sec, gue))
        return f"{bulls}A{cows}B"
