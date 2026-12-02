class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        s=0
        e=len(numbers)-1
        while s<e:
            total=numbers[s]+numbers[e]
            if total==target:
                return[s+1,e+1]
            elif total>target:
                e-=1
            else:
                s+=1
