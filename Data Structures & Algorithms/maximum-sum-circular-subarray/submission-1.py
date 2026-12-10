class Solution:
    def maxSubarraySumCircular(self, nums: List[int]) -> int:

        n = len(nums)
        max_seen = float('-inf')

        for i, num in enumerate(nums):
            cur_sum = 0
            visited = 0
            j = i
            while visited < n:
                cur_sum += nums[j]
                max_seen = max(max_seen, cur_sum)
                j = (j+1) % n
                visited += 1

        return max_seen

        
        