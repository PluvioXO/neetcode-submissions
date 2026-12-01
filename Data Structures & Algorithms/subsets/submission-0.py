class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        ans = [[]]
        def make(cIdx):
            nonlocal ans; 
            if cIdx == len(nums):
                return; 
            idx = len(ans)-1
            while idx > -1: 
                ans.append(ans[idx]+[nums[cIdx]])
                idx -= 1
            make(cIdx+1)
        make(0)
        return ans; 
