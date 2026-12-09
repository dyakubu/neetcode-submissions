from functools import cache
class Solution:
    def jump(self, nums: List[int]) -> int:

        @cache
        def _jump(i):
            if i >= len(nums) - 1:
                return 0

            jumps = float('inf')

            for j in range(nums[i]):
                jumps = min(jumps, 1 + _jump(i + j + 1))

            return jumps

        return _jump(0)