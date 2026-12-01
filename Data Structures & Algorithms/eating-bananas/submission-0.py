class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        def canFinish(k):
            temp = 0 
            for item in piles: 
                if item // k == item / k:
                    temp += item // k 
                else:
                    temp += item // k + 1
            return temp <= h 
        l,r = 1, max(piles) # r will always be true, l is always false so the boundry is inbetween. 
        ans = 0 
        while l <= r: 
            mid = (l+r) // 2
            if canFinish(mid):
                ans = mid 
                r = mid - 1 
            else:
                l = mid + 1 
        return ans; 