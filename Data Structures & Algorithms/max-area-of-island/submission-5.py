class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        dirs = [[1,0], [0,1], [-1,0], [0,-1]]
        ROWS, COLS = len(grid), len(grid[0])
        res = 0
        self.count = 0

        def dfs(r, c):
            self.count += 1
            area = 1
            grid[r][c] = 0 

            for x, y in dirs:
                nr, nc = r + x, c + y
                if min(nr, nc) >= 0 and nr < ROWS and nc < COLS and grid[nr][nc] == 1:
                    area += dfs(nr, nc)
            return area
        
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 1:
                    self.count = 0
                    
                    res = max(res, dfs(r,c))
        
        return res


        