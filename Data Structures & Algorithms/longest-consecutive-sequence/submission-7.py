class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if nums == []:
            return 0
        
        seen = set(nums)
        longest = 1
        new = sorted(seen)
        current = 1

        for i in range(len(new)-1):
            nex = new[i] + 1
            if new[i+1] == nex:
                current += 1
            if new[i+1] != nex:
                current = 1
            if current > longest:
                longest = current
            if new[i+1] != nex:
                current = 1
    
        return longest
        
# use a set not a list
# edge case of 0 - fixed 