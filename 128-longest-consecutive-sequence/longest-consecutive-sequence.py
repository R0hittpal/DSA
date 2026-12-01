class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        longest=0
        hash_map=set(nums)
        for i in hash_map:
            if i-1 not in hash_map:
                count=1
                x=i
                while x+1 in hash_map:
                    x+=1
                    count+=1
                longest=max(longest,count)

        return longest

        