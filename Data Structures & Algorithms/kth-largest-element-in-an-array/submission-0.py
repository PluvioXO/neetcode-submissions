class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        # for this we need to use a max heap. 
        nums.sort(reverse=True)
        return nums[k-1]
        