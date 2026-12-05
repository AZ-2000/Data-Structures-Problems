def backtrack_dfs_dp(s, worddict, left, right, dp, cut = False, extend = False):
    if right >= len(s):
        return False
    else:
        if (left,right) in dp:
            return dp[(left,right)]
        if s[left:right+1] in worddict:
            if right == len(s) -1:
                return True
            else:
                cut = backtrack_dfs_dp(s,worddict, right+1, right+1, dp)
        extend = backtrack_dfs_dp(s, worddict, left, right+1, dp)

        dp[(left,right)] = cut or extend
    return dp[(left,right)]

class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        dp = {}
        wordDict = set(wordDict)
        cut, extend = False, False
        res = backtrack_dfs_dp(s, wordDict, 0, 0, dp, cut, extend)
        return res
