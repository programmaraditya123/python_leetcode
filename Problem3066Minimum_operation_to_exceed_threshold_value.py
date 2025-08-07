import heapq
# Input: 
nums = [2,11,10,1,3]
k = 10
# Output: 2
# Explanation: In the first operation, we remove elements 1 and 2, then add 1 * 2 + 2 to nums. nums becomes equal to [4, 11, 10, 3].
# In the second operation, we remove elements 3 and 4, then add 3 * 2 + 4 to nums. nums becomes equal to [10, 11, 10].
# At this stage, all the elements of nums are greater than or equal to 10 so we can stop.
# It can be shown that 2 is the minimum number of operations needed so that all elements of the array are greater than or equal to 10.
# Example 2:

# Input: 
# nums = [1,1,2,4,9]
# k = 20
# Output: 4
# Explanation: After one operation, nums becomes equal to [2, 4, 9, 3].
# After two operations, nums becomes equal to [7, 4, 9].
# After three operations, nums becomes equal to [15, 9].
# After four operations, nums becomes equal to [33].
# At this stage, all the elements of nums are greater than 20 so we can stop.
# It can be shown that 4 is the minimum number of operations needed so that all elements of the array are greater than or equal to 20.

# o = 0
# def high(nums):
#     return all(x >= k for x in nums)

# while high(nums) == False:
#     nums.sort()
#     a=nums[0]
#     b=nums[1]
#     nums.remove(a)
#     nums.remove(b)
#     c = a*2+b
#     nums.append(c)
#     o = o+1
# print(o)

heapq.heapify(nums)
O = 0

while nums[0] < k:
    if len(nums) < 2:
        print(-1)
    
    s = heapq.heappop(nums)
    s_s  = heapq.heappop(nums)

    v = s * 2 + s_s 
    heapq.heappush(nums,v)
    O = O+1
print(O)
