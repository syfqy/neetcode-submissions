class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        unique = set(nums)
        starts = {}

        for n in unique:
            if n-1 in unique:
                continue
            starts[n] = 1
        
        longest = 0
        for s in starts:
            nxt = s+1
            while nxt in unique:
                starts[s] +=1
                nxt +=1
            longest = max(longest, starts[s])
        print(starts)
        
        return longest
