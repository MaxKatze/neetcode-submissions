import heapq
class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.k = k
        heapq.heapify(nums)
        self.myheap = nums
        while len(self.myheap) > k:
            heapq.heappop(self.myheap)

    def add(self, val: int) -> int:
        heapq.heappush(self.myheap, val)
        if len(self.myheap) > self.k:
            heapq.heappop(self.myheap)
        return self.myheap[0]