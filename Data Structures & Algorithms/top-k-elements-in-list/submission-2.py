class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = {}
        seen = set()
        top_k = []

        for n in nums:
            if n in seen:
                continue
            count = nums.count(n)
            if count in counts:
                counts[count].append(n)
            else:
                counts[count] = [n]
            seen.add(n)
            
        i = len(nums)
        while len(top_k) < k:
            if i in counts:
                top_k.extend(counts[i])
            i-=1
        
        return top_k
        