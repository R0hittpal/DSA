class Solution:
    def findContentChildren(self, g: list[int], s: list[int]) -> int:
       g.sort()
       s.sort()
       j=0
       i=0
       n=len(g)
       m=len(s)
       count=0
       while i<n and j<m:
            if s[j]>=g[i]:
                count+=1
                i+=1
            j+=1
       return count
