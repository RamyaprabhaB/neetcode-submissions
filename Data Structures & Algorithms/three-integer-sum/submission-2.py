class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        n=len(nums)
        nums.sort()
        x=[]
        for i in range(n):
            if i>0 and nums[i]==nums[i-1]:
                continue
            l=i+1
            r=n-1
            while l<r:
                curr=nums[l]+nums[r]+nums[i]
                if curr >0:
                    r-=1
                if curr<0:
                    l+=1
                if curr==0:
                    x.append([nums[l],nums[r],nums[i]])
                    l+=1
                    while  nums[l]==nums[l-1] and l<r:
                        l+=1                
        return x