class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = {}
        top_k = []

        for n in nums:
            if n in counts:
                counts[n]+=1
            else:
                counts[n]=1
        
        reverse_counts = {v:k for k, v in counts.items()}
        i = len(nums)
        while len(top_k) < k:
            if i in reverse_counts:
                top_k.append(reverse_counts[i])
            i-=1
        
        return top_k
        