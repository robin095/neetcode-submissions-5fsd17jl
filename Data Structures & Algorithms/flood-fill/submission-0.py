class Solution:
    def floodFill(self, image: List[List[int]], sr: int, sc: int, color: int) -> List[List[int]]:
        ROWS, COLUMNS = len(image), len(image[0])
        starting_color = image[sr][sc]

        def dfs(image, sr, sc, color, starting_color):
            if sr == ROWS or sc == COLUMNS or sr < 0 or sc < 0 or image[sr][sc] != starting_color or image[sr][sc] == color:
                return
            image[sr][sc] = color

            dfs(image, sr+1, sc, color, starting_color)
            dfs(image, sr-1, sc, color, starting_color)
            dfs(image, sr, sc+1, color, starting_color)
            dfs(image, sr, sc-1, color, starting_color)
        
        dfs(image, sr, sc, color, starting_color)
        return image
