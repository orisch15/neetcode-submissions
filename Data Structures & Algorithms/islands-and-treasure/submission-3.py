class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:

        # multisource bfs from every treasure
        visit = set()
        q = deque()
        ROWS, COLS = len(grid), len(grid[0])
        dirc = [[1,0],[0,1],[-1,0],[0,-1]]

        def addNode(r,c):

            if min(r,c) < 0 or r == ROWS or c == COLS or (r,c) in visit or grid[r][c] == -1:
                return
            visit.add((r,c))
            q.append((r,c))
        
        # add all treasures to q
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 0:
                    addNode(r,c)
        dist = 0 # because round 1 is the treasures
        while q:
            for _ in range(len(q)):
                r, c = q.popleft()
                grid[r][c] = dist
                for d1, d2 in dirc:
                    nr, nc = r + d1, c + d2
                    addNode(nr, nc)
            dist += 1
        

        


        