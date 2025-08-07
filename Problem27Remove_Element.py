#Input: 
#nums = [3,2,2,3]
nums = [0,1,2,2,3,0,4,2]
val = 2
#Output: 2,
# nums = [2,2,_,_]

#Input: 
#nums = [0,1,2,2,3,0,4,2],
# val = 2
# #Output: 5, 
# nums = [0,1,4,0,3,_,_,_]

print(nums[:])
for i in nums[:]:
    if val == i:
        nums.remove(i)
print(nums)

 
 
 