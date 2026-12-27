class Solution:
    def nthSuperUglyNumber(self, n: int, primes: List[int]) -> int:
        ugly = [1]
        idx = [0] * len(primes)  # pointer into ugly for each prime
        cand = list(primes)      # next candidate for each prime
        while len(ugly) < n:
            nxt = min(cand)
            ugly.append(nxt)
            for i, p in enumerate(primes):
                if cand[i] == nxt:
                    idx[i] += 1
                    cand[i] = ugly[idx[i]] * p
        return ugly[n - 1]
