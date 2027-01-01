class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        unique = set(nums)
        left = {}
        right = {}

        for n in unique:
            if n-1 in unique:
                right[n-1] = n
            if n+1 in unique:
                left[n+1] = n
        
        longest = 0
        # print(left, right)
        starts = [k for k in right.keys() if k not in left.keys()]
        ends = [k for k in left.keys() if k not in right.keys()]
        sequences = zip(starts, ends)
        longest = 0
        for s, e in sequences:
            longest = max(longest, e-s+1)

        return longest
