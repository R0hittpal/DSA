class Solution:
    def singleNonDuplicate(self, nums: List[int]) -> int:
        low=1
        high=len(nums)-2
        n=len(nums)
        if n==1:
            return nums[0]
        if nums[0]!=nums[1]:
            return nums[0]
        if nums[n-1]!=nums[n-2]:
            return nums[n-1]
        
        while low<=high:
            mid=(low+high)//2
            if nums[mid]!=nums[mid+1] and nums[mid]!=nums[mid-1]:
                return nums[mid]
            elif (mid%2==0 and nums[mid]==nums[mid+1]) or(mid%2!=0 and nums[mid]==nums[mid-1]) :
                low=mid+1
            elif (mid%2==0 and nums[mid]==nums[mid-1]) or(mid%2!=0 and nums[mid]==nums[mid+1]) :
                high=mid-1
        return -1

        