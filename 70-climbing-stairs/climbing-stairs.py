class Solution:
    def climbStairs(self, n: int) -> int:
        dp=[-1]*(n+1)
        def solve(n):
            if n == 0 or n == 1:
                return 1

            if dp[n] != -1:
                return dp[n]
                            
            left=solve(n-1)
            right=solve(n-2)
            dp[n]=left+right
            return dp[n]
        return solve(n)

        