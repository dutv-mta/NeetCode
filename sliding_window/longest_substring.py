class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        result = []
        left = 0
        right = 1

        result.append(s[left])
        max_length = len(result)

        while right < len(s):
            if s[left] != s[right]:
                if s[right] not in result:
                    result.append(s[right])
                else:
                    max_length = max(len(result), max_length)
                    left = right
                    result = []
                    result.append(left)
                max_length = max(len(result), max_length)
                right += 1
            else:
                left += 1
                right += 1

        return max_length

s = 'pwwkew'
solution = Solution()
solution.lengthOfLongestSubstring(s)