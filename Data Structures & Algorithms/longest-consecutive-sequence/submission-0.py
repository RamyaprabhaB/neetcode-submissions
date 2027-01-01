class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        l=0
        for i in nums:
            if i-1 not in nums:
                x=0
                while i+x in nums:
                    x+=1
                    l=max(x,l)
        return l