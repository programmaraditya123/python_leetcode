# Example 1:

# Input: 
#nums = [10,20,30,5,10,50]
# Output: 65
# Explanation: [5,10,50] is the ascending subarray with the maximum sum of 65.
# Example 2:

# Input: 
#nums = [10,20,30,40,50]
# Output: 150
# Explanation: [10,20,30,40,50] is the ascending subarray with the maximum sum of 150.
# Example 3:

# Input: 
nums = [12,17,15,13,10,11,12]
# Output: 33
# Explanation: [10,11,12] is the ascending subarray with the maximum sum of 33.

#inc_l = 1
 
sum = nums[0]
max_sum = 0
n=len(nums)
for i in range(n-1):
    if nums[i] < nums[i+1]:
        sum = sum + nums[i+1]
         
    else:
        max_sum = max(sum,max_sum)
        sum = nums[i+1]
    max_sum = max(sum,max_sum)    
print(max_sum)
#print(sum)
     