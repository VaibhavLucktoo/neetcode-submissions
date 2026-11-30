class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        
        original_len = len(nums)
        unique_len = len(set(nums))
        if original_len!=unique_len:
            return True
        else: 
            return False