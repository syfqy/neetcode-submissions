class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = {}
        top_k = []
        top = 0

        for n in nums:
            if n in counts:
                counts[n] +=1
            else:
                counts[n] = 1
            top = max(top, counts[n])
        
        reverse_counts = {}
        for n, v in counts.items():
            if v in reverse_counts:
                reverse_counts[v].append(n)
            else:
                reverse_counts[v] = [n]

        # adding top 1
        i = top
        top_k.extend(reverse_counts[i])

        i-=1
        while len(top_k) < k:
            if i in reverse_counts:
                top_k.extend(reverse_counts[i])
            i-=1
        
        return top_k
        