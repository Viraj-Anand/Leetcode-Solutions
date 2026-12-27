class Solution:
    def numRescueBoats(self, people: List[int], limit: int) -> int:
        people = sorted(people)
        i, j, boats = 0, len(people) - 1, 0
        while i <= j:
            # the heaviest person always takes a boat; the lightest joins if they fit
            if people[i] + people[j] <= limit:
                i += 1
            j -= 1
            boats += 1
        return boats
