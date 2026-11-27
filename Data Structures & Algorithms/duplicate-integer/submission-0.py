class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        found : Dict[int, int] = dict()
        for n in nums:
            if n in found: return True
            found[n] = 1
        return False