class Solution:
    def maxSubArray(self, nums: List[int]) -> int:

        running = 0
        max_seen = float('-inf')

        for num in nums:
            if running < 0:
                running = num 
            else:
                running += num 
            max_seen = max(max_seen, running)
        return max_seen

        