class Solution:
    def rob(self, nums: list[int]) -> int:
        n=len(nums)
        dp=[-1]*n
        def solve(ind):
            if ind==0:
                return nums[ind] 
            if ind<1:
                return 0
            if dp[ind] != -1:
                return dp[ind]
            pick=nums[ind]+solve(ind-2) 
        
            nonpick=solve(ind-1)
            dp[ind]=max(pick,nonpick) 
            return dp[ind]
        return solve(n-1)   