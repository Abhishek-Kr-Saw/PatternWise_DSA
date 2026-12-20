class Solution:
    def intersaction(self,arr1: list[list[int]], arr2: list[list[int]]) -> list[int]: 
        s1,e1 = arr1
        s2,e2 = arr2

        return [max(s1,s2),min(e1,e2)]

    def intervalIntersection(self, firstList: list[list[int]], secondList: list[list[int]]) -> list[list[int]]:
        ans = []
        i,j = 0,0
        while i < len(firstList) and j < len(secondList):
            # check if intersect
            if firstList[i][1] >= secondList[j][0] and firstList[i][0] <= secondList[j][1] :
                res = self.intersaction(firstList[i],secondList[j])
                ans.append(res)

            if firstList[i][1] > secondList[j][1]: j += 1
            elif firstList[i][1] < secondList[j][1]: i += 1
            else: 
                i += 1
                j += 1

        return ans
        