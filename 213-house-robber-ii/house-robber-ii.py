class Solution:
    def rob(self, nums: list[int]) -> int:
        
        def solve1(i,nums):
            n = len(nums)
            dp=[-1]*(n)
            def solve(i, arr):
                if i < 0:
                    return 0
                if dp[i]!=-1:
                    return dp[i]

                pick = arr[i] + solve(i-2, arr)
                not_pick = solve(i-1, arr)

                dp[i]= max(pick, not_pick)
                return dp[i]
            return solve(n-1,nums)

        n=len(nums)

        if n == 1:
            return nums[0]

        case1 = solve1(n-2, nums[:-1])
        case2 = solve1(n-2, nums[1:])

        return max(case1, case2)