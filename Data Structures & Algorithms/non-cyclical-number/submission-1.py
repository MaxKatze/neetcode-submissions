class Solution:
    def isHappy(self, n: int) -> bool:
        seen = set()
        while not n == 1 and n not in seen:
            seen.add(n)
            n = self.get_digit_square(n)
        return n == 1
    
    def get_digit_square(self, n: int) -> int:
        rt = 0
        k = n
        while k > 0:
            rt += (k % 10)**2
            k = k // 10
        return rt