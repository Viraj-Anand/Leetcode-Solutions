from typing import List

# Definition for Employee.
# class Employee:
#     def __init__(self, id: int, importance: int, subordinates: List[int]):
#         self.id = id
#         self.importance = importance
#         self.subordinates = subordinates
class Solution:
    def getImportance(self, employees: List['Employee'], id: int) -> int:
        by_id = {e.id: e for e in employees}
        total = 0
        stack = [id]
        while stack:
            e = by_id[stack.pop()]
            total += e.importance
            stack.extend(e.subordinates)
        return total
