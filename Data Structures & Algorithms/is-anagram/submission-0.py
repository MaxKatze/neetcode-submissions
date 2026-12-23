class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        map_s = {}
        map_t = {}

        for x in t:
            if x in map_t:
                map_t[x]+=1
            else:
                map_t[x] = 1

        for b in s:
            if b not in map_t or map_t[b] == 0:
                return False
            if map_t[b] == 1:
                del map_t[b]
            else:
                map_t[b] -= 1
        
        return not map_t
