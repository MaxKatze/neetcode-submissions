import re
class Solution:
    def isPalindrome(self, s: str) -> bool:
        s2 = s.lower()
        s2 = re.sub("[^a-z0-9]","", s2)
        for i in range(len(s2)//2):
            if s2[i] != s2[-i-1]:
                return False
        return True