# Example 1:

# Input: 
# nums1 = [[1,2],[2,3],[4,5]]
# nums2 = [[1,4],[3,2],[4,1]]
# Output: [[1,6],[2,3],[3,2],[4,6]]
# Explanation: The resulting array contains the following:
# - id = 1, the value of this id is 2 + 4 = 6.
# - id = 2, the value of this id is 3.
# - id = 3, the value of this id is 2.
# - id = 4, the value of this id is 5 + 1 = 6.
# Example 2:

# Input: 
nums1 = [[2,4],[3,6],[5,5]]
nums2 = [[1,3],[4,3]]
# Output: [[1,3],[2,4],[3,6],[4,3],[5,5]]
# Explanation: There are no common ids, so we just include each id with its value in the resulting list.

# for i in nums1:
#     print(i)
#     for j in i:
#         print(j)
d = {}
l = []
for i in nums1,nums2:
    for j in i:
        if j[0] in d:
            d[j[0]] = d[j[0]] + j[1]
        else:
            d.update({j[0]:j[1]})
 
a = sorted(d.items())
for d in a:
    l.append(list(d))     

print(l)