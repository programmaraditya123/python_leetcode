#Input: 
# nums1 = [1,2,2,1]
# nums2 = [2,2]
#Output: [2]

#Input: 
nums1 = [4,9,5]
nums2 = [9,4,9,8,4]
#Output: [9,4]
#Explanation: [4,9] is also accepted.

s1 = set(nums1)
s2= set(nums2)
r=list(s1.intersection(s2))
print(r)