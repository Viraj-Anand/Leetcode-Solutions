# Below is the interface for Iterator, which is already defined for you.
#
# class Iterator:
#     def __init__(self, nums):
#         """Initializes an iterator object to the beginning of a list."""
#
#     def hasNext(self):
#         """Returns true if the iteration has more elements."""
#
#     def next(self):
#         """Returns the next element in the iteration."""


class PeekingIterator:
    def __init__(self, iterator):
        self.it = iterator
        self.has_buffered = False  # True when self.buffered holds an element pulled ahead of time
        self.buffered = None

    def peek(self):
        if not self.has_buffered:
            self.buffered = self.it.next()
            self.has_buffered = True
        return self.buffered

    def next(self):
        if self.has_buffered:
            self.has_buffered = False
            return self.buffered
        return self.it.next()

    def hasNext(self):
        return self.has_buffered or self.it.hasNext()
