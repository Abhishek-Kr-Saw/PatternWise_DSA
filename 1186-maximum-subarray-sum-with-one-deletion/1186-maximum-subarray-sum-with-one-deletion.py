class Solution:
    def maximumSum(self, arr: list[int]) -> int:
        nodelete = arr[0]
        onedelete,v2 = float('-inf'),float('-inf')
        res = arr[0]
        for i in range(1,len(arr)):
            prevnodelete = nodelete
            prevonedelete = onedelete

            nodelete = max(nodelete+arr[i] , arr[i])

            if(prevonedelete == float('-inf')): v2 = arr[i]
            else:
                v2 = prevonedelete + arr[i]

            onedelete = max(v2, prevnodelete)

            res = max(res, max(onedelete, nodelete))

        return res

