class Solution:
    def longestPalindrome(self, s: str) -> str:
        maxlength = 0
        sub_str = ""

        for i in range(len(s)):
            l, r = i-1, i + 1
            while l >= 0 and r<len(s) and s[l] == s[r]:
                l -= 1
                r += 1
            
            if (r-l+1) > maxlength:
                maxlength = r-l+1
                sub_str = s[l+1:r]

            l, r = i, i+1
            while l >= 0 and r < len(s) and s[l] == s[r]:
                l -= 1
                r += 1
            if (r-l+1) > maxlength:
                maxlength = r-l+1
                sub_str = s[l+1:r]
        return sub_str



            
            
        
 