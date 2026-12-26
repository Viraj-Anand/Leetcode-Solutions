import random


class RandomizedSet:

    def __init__(self):
        self.vals = []
        self.index = {}  # value -> position in self.vals

    def insert(self, val: int) -> bool:
        if val in self.index:
            return False
        self.index[val] = len(self.vals)
        self.vals.append(val)
        return True

    def remove(self, val: int) -> bool:
        i = self.index.pop(val, None)
        if i is None:
            return False
        last = self.vals.pop()
        if i < len(self.vals):  # move the last element into the hole
            self.vals[i] = last
            self.index[last] = i
        return True

    def getRandom(self) -> int:
        return random.choice(self.vals)


# Your RandomizedSet object will be instantiated and called as such:
# obj = RandomizedSet()
# param_1 = obj.insert(val)
# param_2 = obj.remove(val)
# param_3 = obj.getRandom()
