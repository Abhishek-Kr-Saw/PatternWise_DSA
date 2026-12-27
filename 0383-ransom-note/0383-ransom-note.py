class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        mp = {}
        for char in ransomNote:
            mp[char] = mp.get(char,0)+1

        for char in magazine:
            if char in mp:
                mp[char] = mp.get(char,0)-1
                if mp.get(char,0) == 0: 
                    mp.pop(char)

        return len(mp) == 0