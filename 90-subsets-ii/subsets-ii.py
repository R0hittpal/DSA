class Solution:
    def subsetsWithDup(self, nums: list[int]) -> list[list[int]]:
        nums.sort()
        ans=[]
        path=[]
        def solve(ind):
            ans.append(path.copy())
            for i in range(ind,len(nums)):
                if i>ind and nums[i]==nums[i-1]:
                    continue
                path.append(nums[i])
                solve(i+1)
                path.pop()
        solve(0)
        return ans
