class Solution:
    def maxmum(self,mat,mid,n):
        last=-1
        index=0
        for i in range(n):
            if mat[i][mid]>last:
                last=mat[i][mid]
                index=i
        return index

    def findPeakGrid(self, mat: list[list[int]]) -> list[int]:
        m=len(mat[0])
        n=len(mat)
        low=0
        high=m-1
        while low<=high:
            mid=(low+high)//2

            ele=self.maxmum(mat,mid,n)

            left=mat[ele][mid-1]if mid>0 else -1
            right=mat[ele][mid+1]if mid<m-1 else -1
            if mat[ele][mid]>left and mat[ele][mid]>right:
                return [ele,mid]
            elif mat[ele][mid]<right:
                low=mid+1
            else:
                high=mid-1


