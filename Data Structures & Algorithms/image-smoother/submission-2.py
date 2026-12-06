class Solution:
    def imageSmoother(self, img: List[List[int]]) -> List[List[int]]:
        # with helper matrix
        ROWS,COLS = len(img), len(img[0])
        direct = [(0, 1), (1, 0), (0, -1), (-1, 0),
            (1, 1), (-1, -1), (1, -1), (-1, 1)]
        smoothImg = [[0] * COLS for _ in range(ROWS)]

        for r in range(ROWS):
            for c in range(COLS):
                elemCount = 1 # to include the origin
                elemSum = img[r][c]
                for x, y in direct:
                    nr, nc  = r + x, c + y
                    if 0 <= nr < ROWS and 0 <= nc < COLS:
                        elemCount += 1
                        elemSum += img[nr][nc]
                smoothImg[r][c] = elemSum // elemCount
        return smoothImg

