class Solution(object):
    def minimumCost(self, nums, cost, k):
        n = len(nums)

        pref_num = [0] * (n + 1)
        pref_cost = [0] * (n + 1)
        for i in range(n):
            pref_num[i + 1] = pref_num[i] + nums[i]
            pref_cost[i + 1] = pref_cost[i] + cost[i]

        total_cost_sum = pref_cost[n]

        dp = [float('inf')] * (n + 1)
        dp[0] = 0

        for r in range(1, n + 1):
            cur_num = pref_num[r]
            cur_cost = pref_cost[r]
            for l in range(r):
                subarray_cost = cur_num * (cur_cost - pref_cost[l])
                k_penalty = k * (total_cost_sum - pref_cost[l])
                if dp[l] + subarray_cost + k_penalty < dp[r]:
                    dp[r] = dp[l] + subarray_cost + k_penalty

        return dp[n]