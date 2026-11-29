class Solution:
    def totalFruit(self, fruits: list[int]) -> int:
        low,high,res = 0,0,1
        mp = {}

        while high < len(fruits):
            # include fruits
            mp[fruits[high]] = mp.get(fruits[high],0)+1

            # shrink the window till basket is overloaded
            while len(mp) > 2:
                mp[fruits[low]] -= 1
                if mp[fruits[low]] == 0: 
                    del mp[fruits[low]]
                low += 1

            if len(mp) <= 2:
                res = max(res, high-low+1)
            high += 1
        
        return res