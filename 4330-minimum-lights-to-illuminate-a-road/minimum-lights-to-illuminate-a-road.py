class Solution:
    def minLights(self, lights):
        n = len(lights)
        diff = [0] * (n + 1)

        for i, v in enumerate(lights):
            if v:
                diff[max(0, i-v)] += 1
                diff[min(n, i+v+1)] -= 1

        ans = 0
        cover = 0
        i = 0

        while i < n:
            cover += diff[i]

            if cover:
                i += 1
            else:
                ans += 1
                j = min(i + 1, n - 1)
                diff[max(0, j-1)] += 1
                diff[min(n, j+2)] -= 1
                cover += 1
                i += 1

        return ans