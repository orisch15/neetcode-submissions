class Solution:
    def solve(self, board: List[List[str]]) -> None:
        dirs = [[1,0], [-1,0], [0,1], [0,-1]]
        ROWS, COLS = len(board), len(board[0])
        # min(nr, nc) >= 0 and nr < ROWS and nc < COLS and grid[nr][nc] == 1:
        def dfs(r, c):
            board[r][c] = "T"

            for x, y in dirs:
                nr, nc = r + x, c + y
                if min(nr, nc) >= 0 and nr < ROWS and nc < COLS and board[nr][nc] == "O":
                    board[nr][nc] = "T"
                    dfs(nr, nc)

        for c in range(COLS):
            if board[0][c] == "O":
                dfs(0, c)
            if board[ROWS - 1][c] == "O" :
                dfs(ROWS - 1, c)

        for r in range(ROWS):
            if board[r][0] == "O" :
                dfs(r, 0)
            if board[r][COLS - 1] == "O":
                dfs(r, COLS - 1)
        
        for r in range(ROWS):
            for c in range(COLS):
                if board[r][c] == "O":
                    board[r][c] = "X"
                elif board[r][c] == "T":
                    board[r][c] = "O"



