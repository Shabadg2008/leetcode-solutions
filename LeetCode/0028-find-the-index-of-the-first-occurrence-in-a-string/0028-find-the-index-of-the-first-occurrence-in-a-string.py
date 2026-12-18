class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        for i, char in enumerate(haystack):
            if haystack[i:i + len(needle)] == needle:
                return i

        return -1