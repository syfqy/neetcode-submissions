class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        consec = {n : None for n in nums}
        max_c = 0
        for k, v in consec.items():
            nxt = k+1
            i = 1
            while nxt in consec:
                nxt = nxt+1
                i+=1
            else:
                consec[k] = + i
            max_c = max(max_c, consec[k])
            
        return max_c
            
