num = 9996
num = str(num)
i=0
# for i in range(len(num)):
#     if num[i] == 6:
#         num[i] = 9
#         print(num)
#         i=i+1
#     elif num[i] == 9:
#         num[i] = 6
#         print(num)
#         i=i+1
s= str(num[::-1])
print(s)
t= s.replace("6","9",1)
print(int(t[::-1]))

# leetcode

# class Solution(object):
#     def maximum69Number (self, num):
#         """
#         :type num: int
#         :rtype: int
#         """
#         s= str(num)
#         # u = s[::-1]
#         t= s.replace("6","9",1)
#         return int(t)
                
        