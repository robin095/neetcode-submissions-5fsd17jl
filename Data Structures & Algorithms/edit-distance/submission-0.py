class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        m = len(word1)
        n = len(word2)

        dist = [[0] * (n+1) for i in range(m+1)]
        for i in range(m+1):
            dist[i][0] = i
        for j in range(n+1):
            dist[0][j] = j
        for i in range(1, m+1):
            for j in range(1, n+1):
                if word1[i-1] == word2[j-1]:
                    dist[i][j] = dist[i-1][j-1]
                else:
                    dist[i][j] = 1+ min(dist[i-1][j], dist[i][j-1], dist[i-1][j-1])
        
        return dist[m][n]
        