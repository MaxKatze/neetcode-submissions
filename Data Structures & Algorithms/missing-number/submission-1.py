class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        n = len(nums)
        should_sum = (n*(n+1))//2
        real_sum = sum(nums)
        print(should_sum)
        print(real_sum)
        return should_sum-real_sum