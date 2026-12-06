class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        ROWS, COLUMNS = len(grid), len(grid[0])
        unseen = set()
        for i in range(ROWS):
            for j in range(COLUMNS):
                unseen.add((i,j))
        def dfs(i, j, unseen_points):
            if i >= ROWS or j >= COLUMNS or i < 0 or j < 0:
                return
            if (i,j) not in unseen_points:
                return
            unseen_points.discard((i,j))
            if grid[i][j] == "0": return
            dfs(i-1, j, unseen_points)
            dfs(i+1, j, unseen_points)
            dfs(i, j-1, unseen_points)
            dfs(i, j+1, unseen_points)
        
        count = 0
        while unseen:
            point = next(iter(unseen))
            if grid[point[0]][point[1]] == "1":
                count += 1
            elif grid[point[0]][point[1]] == "0":
                unseen.discard((point[0], point[1]))
                continue
            dfs(point[0], point[1], unseen)
        
        return count
        
