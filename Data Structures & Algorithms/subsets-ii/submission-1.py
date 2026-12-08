class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:

        nums.sort()
        res = []
        path = []

        def _generate_subsets(i):
            res.append(path[:])
            for j in range(i, len(nums)):
                if j > i and nums[j] == nums[j-1]:
                    continue
                path.append(nums[j])
                _generate_subsets(j+1)
                path.pop()
        
        _generate_subsets(0)
        return res
        