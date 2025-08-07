nums1 = [1,2,3,0,0,0]
m = 3
nums2 = [2,5,6]
n = 3

nums1_copy = nums1[:m]
a,b = 0,0
p=0

while a < m and b < n:
    if nums1_copy[a] < nums2[b]:
        nums1[p] = nums1_copy[a]
        a=a+1
    else:
        nums1[p] = nums2[b]
        b=b+1
    p = p+1

while a < m:
    nums1[p] = nums1_copy[a]
    a=a+1
    p=p+1

while b < n:
    nums1[p] = nums2[b]
    b=b+1
    p=p+1

print(nums1)




      

 
    
 


 