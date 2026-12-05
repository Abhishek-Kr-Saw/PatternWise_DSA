class Solution:
    def maximumSum(self, arr: list[int]) -> int:
        nodelete = arr[0]
        onedelete,v2 = float('-inf'),float('-inf')
        res = arr[0]
        for i in range(1,len(arr)):
            prevnodelete = nodelete
            prevonedelete = onedelete

            nodelete = max(nodelete+arr[i] , arr[i])

            if(prevonedelete == float('-inf')):
                onedelete = prevnodelete
            else:
                onedelete = max(prevonedelete + arr[i], prevnodelete)

            res = max(res, max(onedelete, nodelete))

        return res

