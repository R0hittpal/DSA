class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        n=len(nums)
        ans=[]
        path=[]
        def solve(ind):
            if ind==len(nums):
                ans.append(path.copy())
                return
            path.append(nums[ind])
            solve(ind+1)
            path.pop()
            solve(ind+1)
        solve(0)
        return ans

        