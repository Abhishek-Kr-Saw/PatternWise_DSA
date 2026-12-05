class Solution:
    def maximumSum(self, arr: list[int]) -> int:
        nodelete = arr[0]
        onedelete= float('-inf')
        res = arr[0]
        for i in range(1,len(arr)):
            prevnodelete = nodelete
            prevonedelete = onedelete

            # Maximum subarray sum without deletion
            nodelete = max(nodelete+arr[i] , arr[i])

            if(prevonedelete == float('-inf')): 
                # No deletion happened previously -> delete current element
                onedelete = prevnodelete
            else: 
                # Two choices:
                # 1. A deletion already happened -> include current element
                # 2. No deletion happened previously -> delete current element
                onedelete = max(prevonedelete + arr[i], prevnodelete)

            res = max(res, max(onedelete, nodelete))

        return res

