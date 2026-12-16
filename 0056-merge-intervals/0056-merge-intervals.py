class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        if not intervals:
            return []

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
