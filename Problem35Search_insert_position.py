#Input: 
# nums = [1,3,5,6]
# target = 5
# Output: 2

# Input: 
# nums = [1,3,5,6]
# target = 2
# Output: 1

# Input: 
# nums = [1,3,5,6]
# target = 7
# Output: 4

nums =[1,3,5,6]
target = 2

# for i in nums:
#     if i == target:
#         print(nums.index(i))

for j in range(len(nums)):
    if nums[j] > target:
        print(j)
print(len(nums))
     

     

