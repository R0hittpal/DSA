class Solution:
    def candy(self, ratings: list[int]) -> int:
        sumi=1
        i=1
        n=len(ratings)
        while i<n:
            if ratings[i]==ratings[i-1]:
                sumi+=1
                i+=1
                continue
            peak=1
            while i<n and ratings[i]>ratings[i-1]:
                peak+=1
                sumi+=peak
                i+=1
            down=1
            while i<n and ratings[i]<ratings[i-1]:
                sumi+=down
                i+=1
                down+=1
            if down >peak:
                sumi+=(down-peak)
        return sumi