class Solution(object):
    def containsDuplicate(self, nums):
        seen={}
        n=len(nums)
        for i in range(n):
            digit=nums[i]
            if digit in seen:
                return True
            seen[nums[i]]=i
        return False
