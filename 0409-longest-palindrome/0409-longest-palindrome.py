class Solution:
    def longestPalindrome(self, s: str) -> int:
        mp = {}
        for ch in s:
            mp[ch] = mp.get(ch,0)+1

        res = 0
        oddExists = False
        for key,value in mp.items():
            if value % 2 == 0:
                res += value
            else: 
                oddExists = True

        if oddExists == False:
            return res

        for key,value in mp.items():
            if value % 2 == 1:
                res += value - 1

        return res+1