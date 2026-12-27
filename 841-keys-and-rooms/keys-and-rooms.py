class Solution:
    def canVisitAllRooms(self, rooms: List[List[int]]) -> bool:
        # Iterative DFS from room 0: O(rooms + keys).
        seen = {0}
        stack = [0]
        while stack:
            for key in rooms[stack.pop()]:
                if key not in seen:
                    seen.add(key)
                    stack.append(key)
        return len(seen) == len(rooms)
