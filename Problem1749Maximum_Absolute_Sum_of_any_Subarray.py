# Example 1:

# Input: 
#nums = [1,-3,2,3,-4]
# Output: 5
# Explanation: The subarray [2,3] has absolute sum = abs(2+3) = abs(5) = 5.
# Example 2:

# Input: 
nums = [2,-5,1,-4,3,-2]
# Output: 8
# Explanation: The subarray [-5,1,-4] has absolute sum = abs(-5+1-4) = abs(-8) = 8.

# Sum = 0
# max_sum = 0
# for i in range(len(nums)):
#     for j in range(i+1,len(nums)+1):
#         Sum = abs(sum(nums[i:j]))
#         max_sum =  max(Sum,max_sum)

# print(max_sum)

max_res = nums[0]
max_ending = nums[0]
min_res = nums[0]
min_ending = nums[0]
for i in range(1,len(nums)):
    max_ending = max(max_ending + nums[i],nums[i])
    max_res = max(max_ending,max_res)
    min_ending = min(min_ending + nums[i],nums[i])
    min_res = min(min_ending,min_res)


 
print(max(abs(min_res),abs(max_res)))

    
