class Solution:
    def combinationSum(self, candidates, target):
        ans = []

        def solve(i, total, temp):
            if total == target:
                ans.append(temp[:])
                return

            if total > target or i == len(candidates):
                return

            temp.append(candidates[i])
            solve(i, total + candidates[i], temp)

            temp.pop()
            solve(i + 1, total, temp)

        solve(0, 0, [])
        return ans