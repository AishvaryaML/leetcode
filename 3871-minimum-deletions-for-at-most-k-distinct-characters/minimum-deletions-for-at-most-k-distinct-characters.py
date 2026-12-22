class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freq={}
        for c in s:
                freq[c]=freq.get(c,0)+1
        counts=sorted(freq.values())

        d=len(counts)-k

        if d<=0:
            return 0
        
        return sum(counts[:d])
        