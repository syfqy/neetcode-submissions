class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        consec = {n : None for n in nums}
        max_c = 0
        for k, v in consec.items():
            i = 1
            nxt = k+1
            while nxt in consec:
                if consec[nxt]:
                    i = consec[nxt]+1
                    break
                else:
                    nxt = nxt+1
                    i+=1
            consec[k] = i
            max_c = max(max_c, consec[k])
        # print(consec)
        return max_c
            
