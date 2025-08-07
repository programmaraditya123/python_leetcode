#Input: 
#nums = [1,3,5,4,7]
#Output: 3

#Input:
#nums = [2,2,2,2,2]
#Output: 1
#nums = [1,3,5,7]
#nums =[1,3,5,4,2,3,4,5]
nums = [1]

max_len=0
j=1
for i in range(1,len(nums)):
    if nums[i] > nums[i-1]:
        j=j+1
    else:
        j=1
    # max_len = max(max_len,j)
    # print(j,"000000000")
print(max(max_len,j))
print(j)
