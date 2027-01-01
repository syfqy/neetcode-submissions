class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        c_counts = []
        for s in strs:
            counts = {}
            for c in s:
                if c in counts:
                    counts[c] +=1
                else:
                    counts[c] = 1
            c_counts.append(counts)
        seen = set()
        anagrams_list = []
        for i in range(len(c_counts)):
            if i in seen:
                continue

            anagrams = [strs[i]]
            for j in range(i+1, len(c_counts)):
                if j not in seen:
                    if c_counts[i] == c_counts[j]:
                        anagrams.append(strs[j])
                        seen.add(j)

            anagrams_list.append(anagrams)
        
        return anagrams_list