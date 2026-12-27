from collections import deque


class Solution:
    def catMouseGame(self, graph: List[List[int]]) -> int:
        # State (mouse, cat, turn); turn 0 = mouse moves, 1 = cat moves.
        # Retrograde analysis: propagate known results backwards from terminal states.
        n = len(graph)
        DRAW, MOUSE, CAT = 0, 1, 2
        result = [[[DRAW] * 2 for _ in range(n)] for _ in range(n)]
        degree = [[[0] * 2 for _ in range(n)] for _ in range(n)]
        for m in range(n):
            for c in range(n):
                degree[m][c][0] = len(graph[m])
                degree[m][c][1] = len(graph[c]) - (0 in graph[c])
        q = deque()
        for i in range(1, n):
            for t in range(2):
                result[0][i][t] = MOUSE
                q.append((0, i, t, MOUSE))
                result[i][i][t] = CAT
                q.append((i, i, t, CAT))
        while q:
            m, c, t, r = q.popleft()
            pt = 1 - t  # the player who moved into this state
            if pt == 0:
                prevs = [(pm, c) for pm in graph[m]]
            else:
                prevs = [(m, pc) for pc in graph[c] if pc != 0]
            for pm, pc in prevs:
                if result[pm][pc][pt] != DRAW:
                    continue
                mover_wins = (pt == 0 and r == MOUSE) or (pt == 1 and r == CAT)
                if mover_wins:
                    result[pm][pc][pt] = r
                    q.append((pm, pc, pt, r))
                else:
                    degree[pm][pc][pt] -= 1
                    if degree[pm][pc][pt] == 0:
                        result[pm][pc][pt] = r
                        q.append((pm, pc, pt, r))
        return result[1][2][0]
