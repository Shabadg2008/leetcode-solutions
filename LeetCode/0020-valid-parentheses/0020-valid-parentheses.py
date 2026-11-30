class Solution:
    def isValid(self, s: str) -> bool:
        close = {
            ")": "(",
            "]": "[",
            "}": "{"
        }
        value = []

        for i in s:
            if i in close:
                if not value:
                    return False
                top = value.pop()
                if close[i] != top:
                    return False
            else:
                value.append(i)
        if value:
            return False
        else:
            return True
