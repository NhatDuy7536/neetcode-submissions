class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        closeToOpen = { ")" : "(", "}" : "{", "]" : "["}
        for value in s:
            if value in closeToOpen:
                if stack and stack[-1] == closeToOpen[value]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(value)
        return True if not stack else False