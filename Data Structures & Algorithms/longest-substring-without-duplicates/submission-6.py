class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # sliding window, init left and right pointers
        l, r = 0, 0
        # init set of unique chars, only care abt num of chars in sub, not necessarily order
        unique_chars = set()
        # track longest since unique chars will change
        max_n = 0

        while r < len(s):
            c = s[r]
            if c not in unique_chars:
                unique_chars.add(c)
                max_n = max(max_n, len(unique_chars))
                r+=1
            else:
                # curr char is dupe, move sliding window until no longer dupe
                unique_chars.remove(s[l])
                l+=1

        return max(max_n, len(unique_chars))