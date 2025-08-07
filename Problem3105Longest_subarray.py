# Example 1:

# Input: 
#nums = [1,4,3,3,2]

# Output: 2

# Explanation:

# The strictly increasing subarrays of nums are [1], [2], [3], [3], [4], and [1,4].

# The strictly decreasing subarrays of nums are [1], [2], [3], [3], [4], [3,2], and [4,3].

# Hence, we return 2.

# Example 2:

# Input: 
#nums = [3,3,3,3]

# Output: 1

# Explanation:

# The strictly increasing subarrays of nums are [3], [3], [3], and [3].

# The strictly decreasing subarrays of nums are [3], [3], [3], and [3].

# Hence, we return 1.

# Example 3:

# Input: 
nums = [3,2,1]

# Output: 3

# Explanation:

# The strictly increasing subarrays of nums are [3], [2], and [1].

# The strictly decreasing subarrays of nums are [3], [2], [1], [3,2], [2,1], and [3,2,1].

# Hence, we return 3

 
# leng = 0
# max_len =0

# sub_array =[]
# for i in range(len(nums)):
#     for j in range(i+1,len(nums)+1):
#         sub_array.append(nums[i:j])
# #print(sub_array)

# for a in sub_array:
#      if a == a.sort():
#          max_len = max(max_len,len(a))
#      elif a == a.sort(reverse = True):
#          max_len = max(max_len,len(a))
# print(max_len)
# print(leng)

inc_l = 1
dec_len =1
max_l = 1

for i in range(1,len(nums)):
    if nums[i-1] < nums[i]:
        inc_l += 1
        dec_len = 1
    elif nums[i-1] > nums[i]:
        dec_len += 1
        inc_l = 1
    else:
        inc_l = 1
        dec_len =1
    max_l = max(inc_l,dec_len,max_l)
print(max_l)
         