class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        # we want to produce a max heap for the stream. 
        self.stream = nums
        heapq.heapify_max(self.stream)
        self.k = k 

    def add(self, val: int) -> int:
        heapq.heappush_max(self.stream, val)
        counter, localHeap = 0, self.stream.copy() 
        while len(localHeap) > 0 and counter < self.k:
            current = heapq.heappop_max(localHeap)
            counter += 1 
        return current; 
