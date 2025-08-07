s=["h","e","l","l","o"]
 
left =0
right = len(s) - 1
 
while left < right:
    s[left] , s[right]  = s[right] , s[left]
    left = left +1
    right = right -1 
else:
    print(s)

# class Solution(object):
#     def reverseString(self, s):
#         left = 0
#         right = len(s) - 1
#         while left < right:
#             s[left] , s[right] = s[right] , s[left]
#             right = right + 1
#             left = left - 1
#         else:
#             return s