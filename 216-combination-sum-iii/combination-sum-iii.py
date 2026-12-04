class Solution:
    def combinationSum3(self, k: int, n: int) -> list[list[int]]:

        ans=[]
        path=[]
        def solve(ind,sumi):
            if len(path)==k:
                if sumi==n:
                    ans.append(path.copy())
                return
            if sumi >= n:
                return
            for i in range(ind,10):
                path.append(i)
                solve(i+1,sumi+i)
                path.pop()
        solve(1,0)
        return ans
    
       