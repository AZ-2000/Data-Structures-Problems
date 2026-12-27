def backtrack_dfs(s, p, i, j):
    if j == 0:
        return i == 0
    if i == 0:
        return (j >= 2 and p[j-1] == '*' and backtrack_dfs(s, p, i, j-2))
    if s[i-1] == p[j-1] or p[j-1] == '.':
        return backtrack_dfs(s, p, i - 1, j - 1)
    if p[j-1] == "*" and j > 1:
        return backtrack_dfs(s, p, i, j-2) or ((p[j-2] == s[i-1] or p[j-2]=='.') and backtrack_dfs(s,p, i-1,j))
    return False

class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        return backtrack_dfs(s, p, len(s), len(p))