class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        ROWS, COLUMNS = len(grid), len(grid[0])
        count = 0
        def dfs(i, j):
            if i < 0 or j < 0 or i >= ROWS or j >= COLUMNS or grid[i][j] != 1:
                return
            else:
                nonlocal count
                grid[i][j] = 0
                count += 1
                dfs(i+1, j)
                dfs(i-1, j)
                dfs(i, j+1)
                dfs(i, j-1)
        
        max_count = 0

        for i in range(ROWS):
            for j in range(COLUMNS):
                if grid[i][j] != 1:
                    continue
                else:
                    count = 0
                    dfs(i,j)
                    max_count = max(max_count, count)
        
        return max_count