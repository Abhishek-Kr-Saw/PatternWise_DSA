class Solution:

    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        intervals.sort(key=lambda x:x[0])
        ans = [intervals[0]]
        k = 0

        for i in range(1,len(intervals)):
            if intervals[i][0] <= ans[k][1]: #need to merge
                ans[k] = [ans[k][0], max(ans[k][1], intervals[i][1])]
            else: # no need to merge
                ans.append(intervals[i])
                k += 1

        return ans

    def insert(self, intervals: list[list[int]], newInterval: list[int]) -> list[list[int]]:

        if not intervals:
            return [newInterval]

        ans = []
        inserted = False

        for i in range(len(intervals)):
            if not inserted and intervals[i][0] > newInterval[0]:
                ans.append(newInterval)
                inserted = True
            
            ans.append(intervals[i])
            
            if not inserted:
                ans.append(newInterval)

        return self.merge(ans)