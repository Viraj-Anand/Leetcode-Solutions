class MyQueue:

    def __init__(self):
        self.inbox = []   # new elements are pushed here
        self.outbox = []  # reversed copy; its top is the queue front

    def push(self, x: int) -> None:
        self.inbox.append(x)

    def _shift(self) -> None:
        # Only refill when outbox is empty, so each element moves at most
        # once and every operation is amortized O(1).
        if not self.outbox:
            while self.inbox:
                self.outbox.append(self.inbox.pop())

    def pop(self) -> int:
        self._shift()
        return self.outbox.pop()

    def peek(self) -> int:
        self._shift()
        return self.outbox[-1]

    def empty(self) -> bool:
        return not self.inbox and not self.outbox


# Your MyQueue object will be instantiated and called as such:
# obj = MyQueue()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.peek()
# param_4 = obj.empty()
