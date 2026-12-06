class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        ROWS, COLUMNS = len(grid), len(grid[0])
        fresh = set()
        rotten = deque()

        for i in range(ROWS):
            for j in range(COLUMNS):
                if grid[i][j] == 1:
                    fresh.add((i, j))
                elif grid[i][j] == 2:
                    rotten.append((i,j))
        
        time = 0
        neighbors = [[1,0], [-1,0], [0,1], [0, -1]]
        
        if not fresh:
            return 0

        while rotten:
            if not fresh:
                return time
            for i in range(len(rotten)):
                r,c = rotten.popleft()
                for dr, dc in neighbors:
                    if min(r+dr, c+dc) < 0 or r+dr >= ROWS or c+dc >= COLUMNS or grid[r+dr][c+dc] != 1:
                        continue
                    else:
                        grid[r+dr][c+dc] = 2
                        fresh.remove((r+dr, c+dc))
                        rotten.append((r+dr, c+dc))
            time += 1
        
        return -1

        