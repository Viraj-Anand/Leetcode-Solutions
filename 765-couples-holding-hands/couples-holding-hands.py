class Solution:
    def minSwapsCouples(self, row: List[int]) -> int:
        n = len(row) // 2
        parent = list(range(n))

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        # each seat pair links the two couples sitting in it; answer = n - #components
        comps = n
        for i in range(0, len(row), 2):
            a, b = find(row[i] // 2), find(row[i + 1] // 2)
            if a != b:
                parent[a] = b
                comps -= 1
        return n - comps
