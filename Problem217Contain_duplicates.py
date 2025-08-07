#Input: 
#nums = [1,2,3,1]
#Output: true

# Input:
#nums = [1,2,3,4]
# Output: false

#Input: 
#nums = [1,1,1,3,3,4,3,2,4,2]
#Output: true

nums =[2,14,18,22,22]

nums.sort()
if len(nums) == 1:
    print("False")
for i in range(1,len(nums)):
    if nums[i-1] == nums[i]:
        print("True")
print("False")

