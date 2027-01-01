class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        unique_chars = set()
        curr, longest = 0, 0
        l, r = 0, 0

        while r < len(s):
            c = s[r]
            # char is non dupe, add to set and continue
            if c not in unique_chars:
                unique_chars.add(c)
                r+=1
                curr+=1
            else:
                # dupe, move left idx, update longest and empty set
                longest = max(longest, curr)
                unique_chars.remove(c)
                curr = 0
                l+=1
        return max(longest, curr)