class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        alphabet = 'abcdefghijklmnopqrstuvwxyz'
        alphabet_counts = {}
        anagrams = []
    
        for s in strs:
            count_key = ''
            for c in alphabet:
                count = s.count(c)
                if count > 0:
                    count_key += count_key + str(count) + c
            if count_key in alphabet_counts:
                alphabet_counts[count_key].append(s)
            else:
                alphabet_counts[count_key] = [s]
            
        for k, v in alphabet_counts.items():
            anagrams.append(v)
        return anagrams
