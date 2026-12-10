class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        d={}
        for i in nums:
            d[i]=d.get(i,0)+1
        s=sorted(d,key=d.get,reverse=True)
        return s[:k]