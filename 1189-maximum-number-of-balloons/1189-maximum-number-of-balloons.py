class Solution:
    def maxNumberOfBalloons(self, text: str) -> int:    
        # mp = {}
        # for char in text:
        #     mp[char] = mp.get(char,0)+1

        # for ch in 'balon':
        #     if ch not in mp: 
        #         return 0
        
        # return min(mp['b'],mp['a'],mp['l']//2,mp['o']//2,mp['n'])

        b=text.count('b')
        a=text.count('a')
        l=text.count('l')//2
        o=text.count('o')//2
        n=text.count('n')
        return min(b,a,l,o,n)