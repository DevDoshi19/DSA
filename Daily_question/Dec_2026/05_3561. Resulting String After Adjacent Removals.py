class Solution:
    def resultingString(self, s: str) -> str:
        stack: list[str] = []
        for c in s :
            if stack :
                diff = abs(ord(stack[-1]) - ord(c))
                if diff ==1 or diff == 25:
                    stack.pop()
                    continue
            stack.append(c)

        return "".join(stack)