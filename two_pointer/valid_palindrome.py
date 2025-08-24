class Solution:
    def isPalindrome(self, s: str) -> bool:
        newStr = ""
        for c in s:
            # Check charactor is alphabet or digit
            if c.isalnum():
                newStr += c.lower()

        return newStr == newStr[::-1]

    def isPalindrome2(self, s: str) -> bool:
        left, right = 0, len(s) - 1

        while left < right:
            if not s[left].isalnum():
                left += 1
                continue

            if not s[right].isalnum():
                right -= 1
                continue

            if s[left].lower() != s[right].lower():
                return False

            left += 1
            right -= 1

        return True
