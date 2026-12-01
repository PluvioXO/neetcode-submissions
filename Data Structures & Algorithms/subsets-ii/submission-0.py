class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        # use a set -> list. 
        ans = [[]] 
        for num in nums: 
            local = ans.copy()
            for item in local: 
               ans.append(item+[num])
        #print(ans)
        seen = set()
        idx = 0
        while idx < len(ans):
            current = str(sorted(ans[idx]))
            if current in seen:
                ans.pop(idx)
            else:
                seen.add(current)
                idx += 1
        return ans; 
