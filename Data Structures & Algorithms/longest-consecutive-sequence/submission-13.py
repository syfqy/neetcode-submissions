class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        unique = set(nums)
        n_to_starts = {}
        starts = {}

        for n in unique:
            m = n-1
            if m in n_to_starts:
                s = n_to_starts[m]
                n_to_starts[n] = s
                if s in starts:
                    starts[s] +=1
                else:
                    starts[s] = 1
            else:
                k = 0
                while m in unique:
                    m-=1
                    k+=1
                starts[n] = k
                n_to_starts[n] = m+1
            # print(n_to_starts)
            # print(starts)

        longest = 0
        for s in starts.keys():
            longest = max(longest, list(n_to_starts.values()).count(s))
            
        return longest


