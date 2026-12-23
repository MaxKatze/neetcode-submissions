class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        sety = set()
        for n in nums:
            if n in sety:
                return True
            sety.add(n)
        return False