class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left = 0
        right = len(nums)-1
        while left <= right:
            pivot_index = left+ ((right-left) // 2)
            if nums[pivot_index] == target:
                return pivot_index
            elif nums[pivot_index] < target:
                left = pivot_index +1
            elif nums[pivot_index] > target:
                right = pivot_index -1
        return -1