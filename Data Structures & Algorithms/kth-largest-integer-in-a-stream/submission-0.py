class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.mylist = nums
        self.k = k

    def add(self, val: int) -> int:
        self.mylist.append(val)
        self.mylist.sort()
        return self.mylist[-self.k]
