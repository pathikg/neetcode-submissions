class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        count_nums = {}
        for num in nums:
            count_nums[num] = count_nums.get(num, 0) + 1
            if count_nums[num] > 1:
                return True
        return False