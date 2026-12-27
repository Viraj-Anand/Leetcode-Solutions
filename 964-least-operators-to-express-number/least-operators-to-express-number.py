class Solution:
    def leastOpsExpressTarget(self, x: int, target: int) -> int:
        # Digit DP over base x. pos/neg = min cost of the digits processed so
        # far when the next higher digit is not / is carried (borrowed).
        pos = neg = k = 0
        while target:
            target, cur = divmod(target, x)
            if k:
                pos, neg = (min(cur * k + pos, (cur + 1) * k + neg),
                            min((x - cur) * k + pos, (x - cur - 1) * k + neg))
            else:
                pos, neg = cur * 2, (x - cur) * 2
            k += 1
        return min(pos, k + neg) - 1
