class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        # לספור רכיבי קשירות
        dirs = [[1,0], [0,1], [-1,0], [0,-1]]
        ROWS, COLS = len(grid), len(grid[0])

        def dfs(r, c):
            grid[r][c] = "0"

            for x, y in dirs:
                nr, nc = r + x, c + y

                if min(nr, nc) >= 0 and nr < ROWS and nc < COLS and grid[nr][nc] == "1":
                    dfs(nr, nc)
        
        res = 0
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == "1":
                    dfs(r, c)
                    res += 1
        return res

            
        