class Solution:
    from math import ceil
    def firstMatchingIndex(self, s: str) -> int:
        for i in range(ceil(len(s)/2)):
            if s[i]== s[len(s)-i-1]:
                return i
        return -1
    