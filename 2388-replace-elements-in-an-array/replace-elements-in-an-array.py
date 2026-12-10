class Solution:
    def arrayChange(self, nums: List[int], operations: List[List[int]]) -> List[int]:

        d = {}

        for i in range(len(nums)):
            d[nums[i]] = i

        for old, new in operations:
            i = d[old]
            nums[i] = new
            d[new] = i
            del d[old]

        return nums