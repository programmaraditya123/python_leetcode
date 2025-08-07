nums = [1,1,2]

i = 0

while i < len(nums) - 1:
    if nums[i] == nums[i+1]:
        nums.pop(i+1)
    else:
        i = i+1

print(len(nums))

# if not nums:
#     print(0)

# i = 0

# for j in range (1,len(nums)):
#     if nums[j] != nums[i]:
#         i = i+1
#         nums[i] = nums[j]
# print(i)
    