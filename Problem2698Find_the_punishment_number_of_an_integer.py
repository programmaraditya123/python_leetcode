# Example 1:

# Input: 
n = 10
# Output: 182
# Explanation: There are exactly 3 integers i in the range [1, 10] that satisfy the conditions in the statement:
# - 1 since 1 * 1 = 1
# - 9 since 9 * 9 = 81 and 81 can be partitioned into 8 and 1 with a sum equal to 8 + 1 == 9.
# - 10 since 10 * 10 = 100 and 100 can be partitioned into 10 and 0 with a sum equal to 10 + 0 == 10.
# Hence, the punishment number of 10 is 1 + 81 + 100 = 182
# Example 2:

# Input: n = 37
# Output: 1478
# Explanation: There are exactly 4 integers i in the range [1, 37] that satisfy the conditions in the statement:
# - 1 since 1 * 1 = 1. 
# - 9 since 9 * 9 = 81 and 81 can be partitioned into 8 + 1. 
# - 10 since 10 * 10 = 100 and 100 can be partitioned into 10 + 0. 
# - 36 since 36 * 36 = 1296 and 1296 can be partitioned into 1 + 29 + 6.
# Hence, the punishment number of 37 is 1 + 81 + 100 + 1296 = 1478
# s=0
#a = [1]
# def S(num):
#     s=0
#     for i in str(num):
#         s = s+int(i)
#     return s
     
# for i in range(2,n):
#     a.append(i*i)

# print(a)
S=[]
s = 0
#a = [1, 9, 10, 36, 45, 55, 82, 91, 99, 100, 235, 297, 506, 729, 999, 1000, 1225, 3025, 7225]
arr = [1,9,10,36,45,55,82,91,99,100,235,297,369,370,379,414,657,675,703,756,792,909,918,945,964,990,991,999,1000]
# for i in range(n):
#     b= i*i
#     if b in a:
#         s= s+b
#         S.append(b)
#     else:
#         continue
# print(s)
# print(S)
for i in arr:
    if i <= n:
        s = s + i*i
    else:
        break
 
print(s)