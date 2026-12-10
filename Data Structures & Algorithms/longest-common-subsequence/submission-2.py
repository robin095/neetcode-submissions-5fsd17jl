class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        m, n = len(text1), len(text2)

        paths = [[0 for _ in range(n+1)] for _ in range(m+1)]

        for i in range(m+1):
            for j in range(n+1):
                if i == 0 or j == 0:
                    paths[i][j] = 0
                elif text1[i-1] == text2[j-1]:
                    paths[i][j] = paths[i-1][j-1] + 1
                else:
                    paths[i][j] = max(paths[i-1][j], paths[i][j-1])
        
        return paths[m][n]


       

        
