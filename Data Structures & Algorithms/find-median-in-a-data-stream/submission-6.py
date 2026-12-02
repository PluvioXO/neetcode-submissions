class MedianFinder:

    def __init__(self):
        self.minHeap = []
        self.maxHeap = [] 
        heapq.heapify(self.minHeap)
        heapq.heapify_max(self.maxHeap)

    def addNum(self, num: int) -> None:
        # minHeap is for the larger half 
        # maxHeap is for the smaller half
        # we want to allocate to the correct one and then rebalance. 
        if len(self.minHeap) < 1: 
            heapq.heappush(self.minHeap, num)
            return
        if num > self.minHeap[0]:
            heapq.heappush(self.minHeap, num)
        else:
            heapq.heappush_max(self.maxHeap, num)

        # we want to ensure that the difference in heap size is leq 1. 
        h1, h2 = len(self.maxHeap), len(self.minHeap)
        if abs(h1-h2) > 1: 
            if h1 > h2:
                item = heapq.heappop_max(self.maxHeap)
                heapq.heappush(self.minHeap, item)
            else:
                item = heapq.heappop(self.minHeap)
                heapq.heappush_max(self.maxHeap, item)

    def findMedian(self) -> float:
        #print("smaller half", self.maxHeap, "larger half", self.minHeap)
        if len(self.minHeap) > len(self.maxHeap):
            return self.minHeap[0]
        elif len(self.minHeap) < len(self.maxHeap):
            return self.maxHeap[0]
        return (self.maxHeap[0] + self.minHeap[0]) / 2
        