class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = {}
        seen = set()
        top_k = []
        top = 0

        for n in nums:
            if n in seen:
                continue
            count = nums.count(n)
            top = max(top, count)
            if count in counts:
                counts[count].append(n)
            else:
                counts[count] = [n]
            seen.add(n)

        top_k.extend(counts[top])
        i = top-1
        while len(top_k) < k:
            if i in counts:
                top_k.extend(counts[i])
            i-=1
        
        return top_k
        