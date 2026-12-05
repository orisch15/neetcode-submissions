class Solution:
    def shortestPathBinaryMatrix(self, grid: List[List[int]]) -> int:
        N = len(grid)
        if grid[0][0] or grid[N - 1][N - 1]:
            return -1
        direct = [(0, 1), (1, 0), (0, -1), (-1, 0),
            (1, 1), (-1, -1), (1, -1), (-1, 1)]
        visit = set([(0,0)])
        q = deque([(0,0)])
        lenght = 1

        while q:
            for _ in range(len(q)):
                r, c = q.popleft()
                if r == N - 1 and c == N - 1:
                    return lenght
                for x, y in direct:
                    nr, nc = r + x, c + y
                    if (0 <= nr < N and 0 <= nc < N and grid[nr][nc] == 0 and (nr, nc) not in visit):
                        q.append((nr, nc))
                        visit.add((nr, nc))
            lenght += 1
        
        return -1





