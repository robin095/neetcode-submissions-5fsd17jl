class Solution:
    def uniquePathsWithObstacles(self, grid: List[List[int]]) -> int:
        if grid[0][0] == 1:
            return 0
        
        m, n = len(grid), len(grid[0])

        row = [0] * n
        row[0] = 1

        for i in range(m):
            for j in range(n):
                if grid[i][j] == 1:
                    row[j] = 0
                elif j > 0:
                    row[j] += row[j-1]
        
        return row[n-1]
                
        