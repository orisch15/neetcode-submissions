class Solution:
    def imageSmoother(self, img: List[List[int]]) -> List[List[int]]:
        # bit mask
        ROWS,COLS = len(img), len(img[0])
        direct = [(0,0), (0, 1), (1, 0), (0, -1), (-1, 0),
            (1, 1), (-1, -1), (1, -1), (-1, 1)]

        for r in range(ROWS):
            for c in range(COLS):
                elemCount = 0 
                elemSum = 0
                for x, y in direct:
                    nr, nc  = r + x, c + y
                    if 0 <= nr < ROWS and 0 <= nc < COLS:
                        elemCount += 1
                        # we want only the 8 bits of the original number
                        elemSum += img[nr][nc] % 256

                        # assign the avg after 8 bits (<<8 is shift left)
                        # ^ is xor
                img[r][c] = img[r][c] ^ (elemSum // elemCount) << 8
            
        for r in range(ROWS):
            for c in range(COLS):
                img[r][c] = img[r][c] >> 8
        return img

