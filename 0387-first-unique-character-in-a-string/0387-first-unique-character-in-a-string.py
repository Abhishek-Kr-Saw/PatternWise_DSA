class Solution:
    def firstUniqChar(self, s: str) -> int:
        mp = {}

        # Step 1: Count frequency
        for ch in s: 
            mp[ch] = mp.get(ch,0)+1
        
        # Step 2: Find first non-repeating character
        for i, ch in enumerate(s):
            if mp[ch] == 1:
                return i
        return -1