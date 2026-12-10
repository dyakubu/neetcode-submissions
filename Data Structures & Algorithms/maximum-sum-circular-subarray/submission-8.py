class Solution:
    def maxSubarraySumCircular(self, nums: List[int]) -> int:

        
        min_seen = float('inf')
        min_running = 0

        for num in nums:
            if min_running > 0:
                min_running = num
            else:
                min_running += num
            min_seen = min(min_seen, min_running)

        max_seen = float('-inf')
        max_running = 0
        for num in nums:
            if max_running < 0:
                max_running = num
            else:
                max_running += num
            max_seen = max(max_seen, max_running)

        combined = max(max_seen, sum(nums) - min_seen)

        return combined if combined > 0 else max(nums)
        