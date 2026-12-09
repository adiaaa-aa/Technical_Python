class Solution(object):
    def hasjump(nums):
        maxReach=0
        for i in range(len(nums)):
            if i>maxReach:
                return False
            maxReach=max(maxReach,i+nums[i])
        return True
    nums=[2,3,1,1,4]
    print(hasjump(nums))