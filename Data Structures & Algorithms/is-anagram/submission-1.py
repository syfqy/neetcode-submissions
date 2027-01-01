class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        s_counts = {c: s.count(c) for c in s}
        t_counts = {c: t.count(c) for c in t}
        return s_counts == t_counts
        