class Solution:
    def getRow(self, rowIndex: int) -> List[int]:
        # One row updated in place, right to left so the values above are still intact: O(k^2) time, O(k) space.
        row = [1] * (rowIndex + 1)
        for i in range(2, rowIndex + 1):
            for j in range(i - 1, 0, -1):
                row[j] += row[j - 1]
        return row
