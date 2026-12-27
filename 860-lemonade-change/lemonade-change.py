class Solution:
    def lemonadeChange(self, bills: List[int]) -> bool:
        # Greedy: for a $20, prefer giving 10+5 (keeps the more flexible 5s).
        fives = tens = 0
        for b in bills:
            if b == 5:
                fives += 1
            elif b == 10:
                if not fives:
                    return False
                fives -= 1
                tens += 1
            else:
                if tens and fives:
                    tens -= 1
                    fives -= 1
                elif fives >= 3:
                    fives -= 3
                else:
                    return False
        return True
