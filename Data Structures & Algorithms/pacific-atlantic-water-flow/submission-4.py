class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        rows, cols = len(heights), len(heights[0])

        directions = [(1,0), (0,1), (-1,0), (0, -1)]

        pac, atl = set(), set()

        def dfs(r, c, visited):
            visited.add((r,c))
            
            for dr, dc in directions:
                nr = r + dr
                nc = c + dc

                if (0 <= nr < rows and 0 <= nc < cols and (nr, nc) not in visited and heights[nr][nc] >= heights[r][c]):           
                    dfs(nr, nc, visited)

        for i in range(rows):
            dfs(i, 0, pac)
            dfs(i, cols - 1, atl)

        for j in range(cols):
            dfs(0, j, pac)
            dfs(rows - 1, j, atl)

        res = []

        for r in range(rows):
            for c in range(cols):
                if (r, c) in pac and (r, c) in atl:
                    res.append([r, c])

        return res

        

                