class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        sety = set(nums)
        n = len(nums)
        print(n)
        for i in range(n+1):
            if not i in sety:
                return i