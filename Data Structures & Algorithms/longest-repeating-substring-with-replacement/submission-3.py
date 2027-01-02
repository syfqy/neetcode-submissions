class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l, r = 0, 0
        freq = {}
        max_len = 0
        f = s[l]

        while r < len(s):
            c = s[r]
            if c in freq:
                freq[c] +=1
            else:
                freq[c] = 1
            
            if freq[c] > freq[f]:
                f = c

            n = r - l + 1
            if n - freq[f] <= k:
                # consume swap
                max_len = max(max_len, n)
            else:
                # cannot swap, move window
                freq[s[l]] -=1
                l+=1
                
            r +=1

        return max_len




