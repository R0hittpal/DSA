class Solution:
    def generateParenthesis(self, n: int) -> list[str]:
        ans=[]
        path=""
        def solve(openn,close,path):
            if len(path)==2*n:
                ans.append(path)
                return
            if openn<n:
                solve(openn+1,close,path+"(")
            if close<openn:
                solve(openn,close+1,path+")")
        solve(0,0,path)
        return ans

