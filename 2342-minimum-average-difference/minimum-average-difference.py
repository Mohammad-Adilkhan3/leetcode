class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)
        ps = [0] * n
        s = 0
        for i in range(n):
            s += nums[i]
            ps[i] = s
            
        min_diff = float('inf')
        ans = 0
        
        for i in range(n):
            left_avg = ps[i] // (i + 1)
            
            if i == n - 1:
                right_avg = 0
            else:
                right_avg = (ps[n - 1] - ps[i]) // (n - i - 1)
                
            diff = abs(left_avg - right_avg)
            if diff < min_diff:
                min_diff = diff
                ans = i
                
        return ans