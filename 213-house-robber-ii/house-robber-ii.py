class Solution:
    def rob(self, nums: list[int]) -> int:
        
        def solve1(i,nums):
            n = len(nums)
            dp=[0]*(n)
            dp[0]=nums[0]
            for i in range(1,n):
                pick=nums[i]
                if i>1:
                    pick+=dp[i-2]
                notpick=dp[i-1]
                dp[i]=max(pick,notpick)
            return dp[n-1]

        n=len(nums)

        if n == 1:
            return nums[0]

        case1 = solve1(n-2, nums[:-1])
        case2 = solve1(n-2, nums[1:])

        return max(case1, case2)