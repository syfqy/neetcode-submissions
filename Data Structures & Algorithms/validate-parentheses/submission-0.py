class Solution:
    def isValid(self, s: str) -> bool:
        parentheses_map = {
            ')':'(',
            '}':'{',
            ']':'[',
        }

        stk = []
        for c in (s):
            if c not in parentheses_map:
                stk.append(c)
            else:
                if parentheses_map[c] == stk[-1]:
                    stk.pop()
        return len(stk) == 0