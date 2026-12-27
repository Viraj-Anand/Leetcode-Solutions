from collections import defaultdict


class FreqStack:

    def __init__(self):
        self.freq = defaultdict(int)
        # stacks[f] holds values in the order they reached frequency f.
        self.stacks = defaultdict(list)
        self.max_freq = 0

    def push(self, val: int) -> None:
        f = self.freq[val] + 1
        self.freq[val] = f
        if f > self.max_freq:
            self.max_freq = f
        self.stacks[f].append(val)

    def pop(self) -> int:
        val = self.stacks[self.max_freq].pop()
        if not self.stacks[self.max_freq]:
            self.max_freq -= 1
        self.freq[val] -= 1
        return val
