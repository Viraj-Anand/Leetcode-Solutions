from collections import deque


class Solution:
    def shortestBridge(self, grid: List[List[int]]) -> int:
        n = len(grid)
        dirs = ((1, 0), (-1, 0), (0, 1), (0, -1))
        start = next((r, c) for r in range(n) for c in range(n) if grid[r][c])
        seen = {start}
        stack = [start]
        while stack:  # flood-fill the first island
            r, c = stack.pop()
            for dr, dc in dirs:
                nr, nc = r + dr, c + dc
                if 0 <= nr < n and 0 <= nc < n and grid[nr][nc] and (nr, nc) not in seen:
                    seen.add((nr, nc))
                    stack.append((nr, nc))
        q = deque((r, c, 0) for r, c in seen)
        while q:  # multi-source BFS across water to the second island
            r, c, d = q.popleft()
            for dr, dc in dirs:
                nr, nc = r + dr, c + dc
                if 0 <= nr < n and 0 <= nc < n and (nr, nc) not in seen:
                    if grid[nr][nc]:
                        return d
                    seen.add((nr, nc))
                    q.append((nr, nc, d + 1))
        return -1
