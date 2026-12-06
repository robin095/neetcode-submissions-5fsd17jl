class Solution:
    def shortestPathBinaryMatrix(self, grid: List[List[int]]) -> int:
        ROWS, COLUMNS = len(grid), len(grid[0])
        visit = set()
        queue = deque()
        visit.add((0,0))
        if grid[0][0] != 0:
            return -1
        queue.append((0,0))
        length = 1
        
        while queue:
            for i in range(len(queue)):
                r,c = queue.popleft()
                if r == ROWS - 1 and c == COLUMNS - 1:
                    return length
                neighbors = [[-1,-1], [-1,0], [1, 1], [0,-1], [0,1], [1,-1], [1,0], [1,1]]
                for dr,dc in neighbors:
                    if min(r+dr, c+dc) < 0 or r+dr >= ROWS or c+dc >= COLUMNS or grid[r+dr][c+dc] == 1 or (r+dr, c+dc) in visit:
                        continue
                    queue.append((r+dr, c+dc))
                    visit.add((r+dr, c+dc))
            length += 1
        
        return -1
