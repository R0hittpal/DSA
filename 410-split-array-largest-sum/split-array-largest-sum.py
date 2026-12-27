class Solution:
    def partion(self,nums,k,mid):
        painter=1
        total=0
        for  i in nums:
            if total+i<=mid:
                total+=i
            else:
                total=i
                painter+=1
        return painter<=k

      
    def splitArray(self, nums: list[int], k: int) -> int:
        low=max(nums)
        high=sum(nums)
        ans=-1
        while  low<=high:
            mid=(low+high)//2
            if self.partion(nums,k,mid):
                ans=mid
                high=mid-1
            else:
                low=mid+1
        return ans
        