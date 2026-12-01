class Solution:
    def trap(self, height: List[int]) -> int:
        # for a given position in the array can we figure out how much rain water can be captured there? 
        # let L be the highest block left of idx and let R be the highest block right of idx, water at idx = min(height[L], height[R]) - height[idx]
        ans = 0 
        if len(height) < 3: 
            return ans; 

        cache = {} # idx -> [L,R]
        idx = len(height)-1
        rHeight = 0
        while idx > -1: 
            rHeight = max(rHeight, height[idx])
            cache[idx] = [None, rHeight]
            idx -= 1 
        idx = 0 
        lHeight = 0 
        while idx < len(height):
            lHeight = max(lHeight, height[idx])
            cache[idx][0] = lHeight
            idx += 1
        #print(cache)
        
        idx = 1
        while idx < len(height)-1: 
            L, R = cache[idx]
            ans += min(L,R) - height[idx]
            idx += 1 
        return ans; 
