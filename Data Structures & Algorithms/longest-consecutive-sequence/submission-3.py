class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums: return 0
        nums = sorted(set(nums))
        print(nums)
        max_c = 1
        c = 1
        last = nums[0]
        for n in nums[1:]:
            if n == last+1:
                c += 1
            else:
                c = 1
            last = n
            max_c = max(max_c, c)
        return max_c 
            

            
        