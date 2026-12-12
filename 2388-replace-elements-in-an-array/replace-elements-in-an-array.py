class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        d={}
        for i,v in enumerate(nums):
            d[v]=i
        for old, new in operations:
            nums[d[old]]= new
            d[new]= d[old]
        return nums