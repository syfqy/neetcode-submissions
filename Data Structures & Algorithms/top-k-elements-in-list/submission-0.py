class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = {}
        # top_k = [0]*k

        for n in nums:
            if n in counts:
                counts[n]+=1
            else:
                counts[n]=1
        r_counts = {v:k for k,v in counts.items()}
        r_counts_sorted = sorted([v for v in r_counts])
        top_k = []
        i = 0
        while i < k:
            v = r_counts_sorted[::-1][i]
            n = r_counts[v]
            i+=1
            top_k.append(n)
        
        return top_k
        