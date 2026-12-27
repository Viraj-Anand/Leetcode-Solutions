class Solution:
    def largestIsland(self, grid: List[List[int]]) -> int:
        n = len(grid)
        label = [[0] * n for _ in range(n)]
        sizes = {}
        dirs = ((1, 0), (-1, 0), (0, 1), (0, -1))
        nxt = 1
        for r in range(n):
            for c in range(n):
                if grid[r][c] == 1 and not label[r][c]:
                    label[r][c] = nxt
                    stack, size = [(r, c)], 0
                    while stack:
                        x, y = stack.pop()
                        size += 1
                        for dx, dy in dirs:
                            a, b = x + dx, y + dy
                            if 0 <= a < n and 0 <= b < n and grid[a][b] == 1 and not label[a][b]:
                                label[a][b] = nxt
                                stack.append((a, b))
                    sizes[nxt] = size
                    nxt += 1
        best = max(sizes.values(), default=0)
        for r in range(n):
            for c in range(n):
                if grid[r][c] == 0:
                    seen = {label[r + dx][c + dy] for dx, dy in dirs
                            if 0 <= r + dx < n and 0 <= c + dy < n and label[r + dx][c + dy]}
                    best = max(best, 1 + sum(sizes[i] for i in seen))
        return best
