class Solution:
    def maxNumberOfBalloons(self, text: str) -> int:    
        mp = {}
        for char in text:
            mp[char] = mp.get(char,0)+1

        for ch in 'balon':
            if ch not in mp: 
                return 0
        
        return min(mp['b'],mp['a'],mp['l']//2,mp['o']//2,mp['n'])