import heapq

class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        # we can calculate the euclidean distance to origin for each point then
        # insert them into a tree then selecting the k top gives k log N complexity 
        # in order to keep that tree balanced we should use a min heap. 

        idx = 0 
        while idx < len(points): 
            points[idx] = [(math.sqrt(points[idx][0]**2 + points[idx][1]**2)), points[idx][0], points[idx][1]]
            idx += 1
        #print(points)

        heapq.heapify(points)
        ans = []
        while k > 0: 
            u, x, y = heapq.heappop(points)
            ans.append([x,y])
            k -= 1 
        return ans