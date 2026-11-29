class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        low,high,res= 0,0,0
        mp = {}

        while high < len(s):
            if mp.get(s[high],0):
                while mp.get(s[high],0) > 0:
                    mp[s[low]] -= 1
                    if mp[s[low]] == 0: del mp[s[low]]
                    low += 1
            mp[s[high]]  = mp.get(s[high],0)+1
            res = max(res, high-low+1)
            high += 1
        return res