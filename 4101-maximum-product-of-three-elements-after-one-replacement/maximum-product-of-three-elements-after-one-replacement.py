class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        a = b = 0

        for x in nums:
            x = abs(x)

            if x > a:
                b = a
                a = x
            elif x > b:
                b = x

        return 100000 * a * b
