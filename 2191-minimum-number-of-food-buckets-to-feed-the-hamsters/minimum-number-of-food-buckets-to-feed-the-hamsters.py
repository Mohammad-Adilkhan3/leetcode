class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        if 'HHH' in f'H{hamsters}H':
            return -1
        return hamsters.replace('H.H', 'B').count('B') + hamsters.replace('H.H', 'B').count('H')