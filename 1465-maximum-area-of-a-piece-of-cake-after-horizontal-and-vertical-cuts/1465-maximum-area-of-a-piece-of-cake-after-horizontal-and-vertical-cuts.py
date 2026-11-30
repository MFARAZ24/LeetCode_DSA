class Solution:
    def maxArea(self, h: int, w: int, horizontalCuts: list[int], verticalCuts: list[int]) -> int:
        max_h = -1
        max_w = -1
        k,l = 0,1
        horizontalCuts = sorted([0]+horizontalCuts+[h])
        #print(horizontalCuts)
        verticalCuts = sorted([0]+verticalCuts+[w])
        while l<len(horizontalCuts):          
            diff = horizontalCuts[l]-horizontalCuts[k]
            #print(diff)
            max_h = max(diff,max_h)
            print(max_h)
            k,l = k+1,l+1
        k,l = 0,1
        while l<len(verticalCuts):
            difff = verticalCuts[l]-verticalCuts[k]
            max_w = max(difff,max_w)
            print(max_w)
            k,l = k+1,l+1


        return (max_h*max_w)% (10**9 + 7)
        