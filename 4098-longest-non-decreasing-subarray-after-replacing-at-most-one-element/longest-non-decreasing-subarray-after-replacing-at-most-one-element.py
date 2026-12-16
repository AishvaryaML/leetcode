
class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)

        pref = [1] * n
        suff = [1] * n

        for i in range(1, n):
            if nums[i] >= nums[i-1]:
                pref[i] = pref[i-1] + 1

        for i in range(n-2, -1, -1):
            if nums[i] <= nums[i+1]:
                suff[i] = suff[i+1] + 1

        ans = max(max(pref), max(suff))

        for i in range(n):
            left = pref[i-1] if i > 0 else 0
            right = suff[i+1] if i < n-1 else 0

            if i > 0 and i < n-1:
                if nums[i-1] <= nums[i+1]:
                    ans = max(ans, left + 1 + right)

            ans = max(ans, left + 1, right + 1)

        return ans
