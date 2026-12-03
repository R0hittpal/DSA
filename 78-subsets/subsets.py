class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        n=len(nums)
        ans=[]
        path=[]
        def solve(ind,path,nums):
            ans.append(path.copy())
            for i in range(ind,n):
                
                path.append(nums[i])
                solve(i+1,path,nums)
                path.pop()
        solve(0,path,nums)
        return ans



        