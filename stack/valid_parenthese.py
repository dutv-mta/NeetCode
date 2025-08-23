class Solution:
    def isValid(self, s: str) -> bool:
        seen = {
            ']': '[',
            '}': '{',
            ')': '('
        }

        stack = []

        for c in s:
            if c in seen:
                if stack and stack[-1] == seen[c]:
                    stack.pop()
                else:
                    stack.append(c)

        return True if not stack else False

s = "[(])"
so = Solution()
print(so.isValid(s))