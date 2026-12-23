class Solution:
    def isHappy(self, n: int) -> bool:
        seen = set()
        slow = n
        fast = self.get_digit_square(n)
        while not fast == 1 and not fast == slow:
            slow = self.get_digit_square(slow)
            fast = self.get_digit_square(self.get_digit_square(fast))
        return fast == 1
    
    def get_digit_square(self, n: int) -> int:
        rt = 0
        k = n
        while k > 0:
            rt += (k % 10)**2
            k = k // 10
        return rt