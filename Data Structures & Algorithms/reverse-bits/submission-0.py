class Solution:
    def reverseBits(self, n: int) -> int:
        p = 0
        for i in range(31, -1, -1):
            p += (n & 1) * (2 ** i)
            n = n >> 1
        return p