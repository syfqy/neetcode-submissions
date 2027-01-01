class Solution:
    def isValid(self, s: str) -> bool:
        parentheses_map = {
            ')':'(',
            '}':'{',
            ']':'[',
        }

        stk = []
        i = 0
        for i in range(len(s)):
            c = s[i]
            if len(stk) == 0:
                stk.append(c)
                continue
            if c in parentheses_map and parentheses_map[c] == stk[-1]:
                stk.pop()
            else:
                stk.append(c)
        return len(stk) == 0