class MyHashSet:

    BUCKETS = 1009  # prime, so keys spread evenly

    def __init__(self):
        self.table = [[] for _ in range(self.BUCKETS)]

    def add(self, key: int) -> None:
        bucket = self.table[key % self.BUCKETS]
        if key not in bucket:
            bucket.append(key)

    def remove(self, key: int) -> None:
        bucket = self.table[key % self.BUCKETS]
        if key in bucket:
            bucket.remove(key)

    def contains(self, key: int) -> bool:
        return key in self.table[key % self.BUCKETS]
