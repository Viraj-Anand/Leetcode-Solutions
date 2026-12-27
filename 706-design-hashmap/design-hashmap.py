class MyHashMap:

    BUCKETS = 1009  # prime, so keys spread evenly

    def __init__(self):
        self.table = [[] for _ in range(self.BUCKETS)]  # each bucket: list of [key, value]

    def put(self, key: int, value: int) -> None:
        bucket = self.table[key % self.BUCKETS]
        for pair in bucket:
            if pair[0] == key:
                pair[1] = value
                return
        bucket.append([key, value])

    def get(self, key: int) -> int:
        for k, v in self.table[key % self.BUCKETS]:
            if k == key:
                return v
        return -1

    def remove(self, key: int) -> None:
        bucket = self.table[key % self.BUCKETS]
        for i, pair in enumerate(bucket):
            if pair[0] == key:
                bucket.pop(i)
                return
