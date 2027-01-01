class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        b={}
        
        for i in nums:
            if i in b:
                b[i]+=1
            else:
                b[i]=1
        x=sorted(b,key=b.get,reverse=True)[:k]
        return x