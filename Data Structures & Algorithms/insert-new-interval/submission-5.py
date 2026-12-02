class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        if len(intervals) < 1:
            return [newInterval]
        newStart, newEnd = newInterval
        ans = [] 
        ptr = 0 
        while ptr < len(intervals): 
            start, end = intervals[ptr]
            # first lets detect no collision. 
            if end < newStart: 
                ans.append([start, end])
            elif start > newEnd:
                ans.append([newStart, newEnd])
                ans.append([start, end])
                newStart, newEnd = 10**9, 10**9
            else: 
                #print(start, end)
                edStart = min(newStart, start)
                edEnd = max(newEnd, end)
                if edEnd == end or ptr == len(intervals)-1:
                    ans.append([edStart, edEnd])
                    newStart, newEnd = 10**9, 10**9
                else:
                    newStart = edStart
            ptr += 1 
        if newStart != 10**9:
            ans.append([newStart, newEnd])
        return ans; 
