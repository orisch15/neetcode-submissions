class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        N = len(matrix)
        # transpose
        for r in range(N):
            for c in range(r + 1, N):
                matrix[r][c], matrix[c][r] = matrix[c][r], matrix[r][c]

        # reverse each row
        for r in range(N):
            matrix[r].reverse()
                

        