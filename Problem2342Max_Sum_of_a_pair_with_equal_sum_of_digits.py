# Example 1:

# Input: 
#nums = [18,43,36,13,7]
# Output: 54
# Explanation: The pairs (i, j) that satisfy the conditions are:
# - (0, 2), both numbers have a sum of digits equal to 9, and their sum is 18 + 36 = 54.
# - (1, 4), both numbers have a sum of digits equal to 7, and their sum is 43 + 7 = 50.
# So the maximum sum that we can obtain is 54.
# Example 2:

# Input: 
nums = [10,12,19,14]
# Output: -1
# Explanation: There are no two numbers that satisfy the conditions, so we return -1.

# def maxsum(nums):
#     def digits_sum(n):
#         return sum(int(d) for d in str(n))
    
#     digits_sum_map = {}
#     maxSum = -1


#     for i in nums:
#         dsum = digits_sum(i)

#         if dsum in digits_sum_map:
#             maxSum = max(maxSum,digits_sum_map[dsum] + i)
#             digits_sum_map[dsum] = max(digits_sum_map[dsum],i)
#         else:
#             digits_sum_map[dsum] = i
#     return maxSum

# a = maxsum(nums)
# print(a)

for a in nums:
    b = str(a)
    print(b[0])