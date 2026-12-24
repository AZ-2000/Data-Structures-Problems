def backtrack_dfs(w1, w2, i,j, dp):
    if i == len(w1) and j == len(w2):
        return 0
    if i == len(w1):
        return len(w2) - j
    if j == len(w2):
        return len(w1) - i
    if dp[i][j]:
        return dp[i][j]
    if w1[i] == w2[j]:
        return backtrack_dfs(w1,w2,i+1, j+1, dp)
    insert = 1 + backtrack_dfs(w1, w2, i, j+1, dp)
    delete = 1 + backtrack_dfs(w1, w2, i+1, j, dp)
    replace = 1 + backtrack_dfs(w1,w2,i+1,j+1, dp)
    dp[i][j] = min(insert, delete, replace)
    return dp[i][j]

class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
          dp = [[0 for _ in range(len(word2))] for _ in range(len(word1))]
          return backtrack_dfs(word1, word2, 0,0, dp)