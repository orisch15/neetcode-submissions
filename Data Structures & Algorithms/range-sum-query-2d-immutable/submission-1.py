class NumMatrix:
    # define prefix matrix, each cell will hold the sum of the rectanglefrom it to 0,0
    # to calculate, we will do: rec = sum(r,c) - above_row(r1-1,c2) - left_col(r2,c1-1) + the intersection in the upright -1, -1
    def __init__(self, matrix: List[List[int]]):
        ROWS, COLS = len(matrix), len(matrix[0])
        # define sumMat to be with extra row and col at the top and left filled up with 0 to avoid edge cases wich involves checking for borders when substructing the left and top
        self.sumMat = [[0] * (COLS + 1) for _ in range(ROWS + 1)]

        for r in range(ROWS):
            #we need to add the prefix until row r in each row and kill it after
            prefix = 0
            for c in range(COLS):
                prefix += matrix[r][c]
                above = self.sumMat[r][c+1]
                self.sumMat[r+1][c+1] = prefix + above


    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:
        row1, col1, row2, col2 = row1 + 1, col1 + 1, row2 + 1, col2 + 1

        buttomRight = self.sumMat[row2][col2]
        above = self.sumMat[row1 - 1][col2]
        left = self.sumMat[row2][col1 - 1]
        topLeft = self.sumMat[row1 - 1][col1 - 1]
        return buttomRight - above - left + topLeft






# Your NumMatrix object will be instantiated and called as such:
# obj = NumMatrix(matrix)
# param_1 = obj.sumRegion(row1,col1,row2,col2)