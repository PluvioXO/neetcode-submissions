class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        # first we want to find the row that the item is on
        l, r = 0, len(matrix)-1
        while l <= r: 
            mid = (l+r)//2
            if matrix[mid][0] <= target and matrix[mid][-1] >= target: 
                # it exists in this item. 
                l = r+1
            elif matrix[mid][0] > target: 
                # we are above, 
                r = mid - 1 
            else:
                l = mid + 1 
        # if target exists in the matrix then it is in the row mid. 
        idx = mid 
        arr = matrix[idx]
        l, r = 0, len(arr)-1
        while l<=r:
            mid = (l+r)//2
            if arr[mid] == target:
                return True
            elif arr[mid] > target: 
                r = mid - 1
            else:
                l = mid + 1 
        return False; 