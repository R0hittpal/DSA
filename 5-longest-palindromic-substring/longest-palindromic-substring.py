class Solution:
    def longestPalindrome(self, s: str) -> str:
        maxi = 0
        temp_left = 0
        temp_right = 0
        n = len(s)

        for i in range(n):
            # Odd-length palindrome
            left = i
            right = i

            while left >= 0 and right < n and s[left] == s[right]:
                if right - left + 1 > maxi:
                    maxi = right - left + 1
                    temp_left = left
                    temp_right = right
                left -= 1
                right += 1

            # Even-length palindrome
            left = i
            right = i + 1

            while left >= 0 and right < n and s[left] == s[right]:
                if right - left + 1 > maxi:
                    maxi = right - left + 1
                    temp_left = left
                    temp_right = right
                left -= 1
                right += 1

        return s[temp_left:temp_right + 1]