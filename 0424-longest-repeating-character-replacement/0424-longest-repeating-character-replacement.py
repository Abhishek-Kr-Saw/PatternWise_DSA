class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        low, high ,maxLen, maxFreq = 0,0,0,0
        mp = {}
        while high < len(s):
            mp[s[high]] = mp.get(s[high],0)+1
            maxFreq = max(maxFreq , mp.get(s[high]))
            
            while (high - low + 1) - maxFreq > k:
                mp[s[low]] -= 1
                #if mp.get(s[low],0) == 0: del mp[s[low]]
                low += 1
            
            maxLen = max(maxLen, high-low+1)
            high += 1
        
        return maxLen