class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        ans=[]
        path=[]
        def solve(ind,path,remaining_target):
            if remaining_target==target:
                ans.append(path.copy())
                return
            if ind==len(candidates) or remaining_target>target:
                return
            path.append(candidates[ind])
            solve(ind,path,remaining_target+candidates[ind])
            path.pop()
            solve(ind+1,path,remaining_target)
        solve(0,path,0)
        return ans



       
        
 