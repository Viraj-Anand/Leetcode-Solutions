class Solution:
    def findSecretWord(self, words: List[str], master: 'Master') -> None:
        def match(a, b):
            return sum(x == y for x, y in zip(a, b))

        cand = list(words)
        while cand:
            # minimax: guess the word whose worst-case remaining bucket is smallest
            best, best_worst = cand[0], len(cand) + 1
            for w in cand:
                buckets = [0] * 7
                for o in cand:
                    buckets[match(w, o)] += 1
                worst = max(buckets[:6]) if len(cand) > 1 else 0
                if worst < best_worst:
                    best, best_worst = w, worst
            m = master.guess(best)
            if m == len(best):
                return
            cand = [w for w in cand if match(best, w) == m]
