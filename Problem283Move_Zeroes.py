# Example 1:

# Input: 
nums = [0,1,0,3,12]
# Output: [1,3,12,0,0]
# Example 2:

# Input: nums = [0]
# Output: [0]



l = []
for i in nums[:]:
    if i == 0:
        l.append(i)
        nums.remove(i)
print(nums+l)

class Solution(object):
    def moveZeroes(self, nums):
        """
        :type nums: List[int]
        :rtype: None Do not return anything, modify nums in-place instead.
        """
        # l = []
        # for i in nums[:]:
        #     if i == 0:
        #         l.append(i)
        #         nums.remove(i)
        # a = nums + l
        a = nums.count(0)
        
        for i in range(a):
            nums.remove(0)
            nums.append(0)
        return nums
        