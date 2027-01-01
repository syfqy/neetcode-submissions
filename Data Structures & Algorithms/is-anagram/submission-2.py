class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        s_counts = {}
        t_counts = {}
        for i in range(len(s)):
            sc, tc = s[i], t[i]
            if sc in s_counts:
                s_counts[sc]+=1
            else:
                s_counts[sc] = 1
            if tc in t_counts:
                t_counts[tc]+=1
            else:
                t_counts[tc] = 1

        return s_counts == t_counts
        