import math
class Solution:
    def countBits(self, n: int) -> List[int]:
        output = [0]
        if n == 0: return output
        for i in range(int(math.log2(n)+1)):
            c = list(map(lambda x: x+1, output))
            output.extend(c)
        return output[:n+1]