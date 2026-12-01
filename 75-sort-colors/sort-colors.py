class Solution:
    def sortColors(self, nums: list[int]) -> None:
        low=0
        mid=0
        n=len(nums)
        high=n-1
        while mid<=high:
            if nums[mid]==0:
                nums[low],nums[mid]=nums[mid],nums[low]
                low+=1
                mid+=1
                
            elif nums[mid]==1:
                mid+=1
            elif nums[mid]==2:
                nums[high],nums[mid]=nums[mid],nums[high]
                high-=1

        