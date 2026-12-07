class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        def can_eat(x):
            h_needed=0
            for p in piles:
                h_needed+=math.ceil(p/x)
            return h_needed<=h
        l=1
        r=max(piles)
        res=r
        while l<=r:
            m=l+(r-l)//2
            if can_eat(m):
                res=m
                r=m-1
            else:
                l=m+1
        return res