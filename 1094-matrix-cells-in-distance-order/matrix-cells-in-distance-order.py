class Solution:
    from collections import defaultdict
    def allCellsDistOrder(self, rows: int, cols: int, rCenter: int, cCenter: int) -> list[list[int]]:
        d=defaultdict(list)
        for i in range(rows):
            for j in range(cols):
                d[abs(i-rCenter)+abs(j-cCenter)].append([i,j])
        res=[]
        for i in sorted(d.keys()):
            res.extend(d[i])
        return res
