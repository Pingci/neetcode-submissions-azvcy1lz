class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])

        def dfs(r, c):

            if r >= 0 and r < ROWS and c >= 0 and c < COLS:
                if grid[r][c] == '1':
                    grid[r][c] = '0'

                    dfs(r + 1, c)
                    dfs(r - 1, c)
                    dfs(r, c + 1)
                    dfs(r, c - 1)

        res = 0

        for i in range(ROWS):
            for j in range(COLS):
                if grid[i][j] == '1':
                    dfs(i, j)
                    res += 1


        return res



