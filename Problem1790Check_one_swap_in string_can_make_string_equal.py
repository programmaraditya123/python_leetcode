# Example 1:

# Input: 
# s1 = "bank"
# s2 = "kanb"
# Output: true
# Explanation: For example, swap the first character with the last character of s2 to make "bank".
# Example 2:

# Input: 
# s1 = "attack"
# s2 = "defend"
# Output: false
# Explanation: It is impossible to make them equal with one string swap.
# Example 3:

# Input: 
# s1 = "kelb"
# s2 = "kelb"
# Output: true
# Explanation: The two strings are already equal, so no string swap operation is required.

# print(''.join(sorted(s1)))
# print(''.join(sorted(s2)))

# a=0
# b=1
# for i in range(len(s1)):
#     for j in range(len(s1)):
#         s1[a] = s1[b]
#         s1[b] = s1[a]
#         if s1 == s2:
#             print("True")
#         else:
#             print("False")

def swap_chars(s, i, j):
    if i > j:
        i, j = j, i   
    return s[:i] + s[j] + s[i+1:j] + s[i] + s[j+1:]


s1="lxt"
s2 ="ltx"
a=0
l=[]
if s1 == s2 and len(s1) > 2:
    print("True")
if s1 != s2:
    for i in range(len(s1)):
        if s1[i] != s2[i]:
            a= a+1
            l.append(i)

# if a > 2 or len(s1) <= 3:
#     print("False")
if a > 2:
    print("False")
elif a == 2 and swap_chars(s1,l[0],l[1]) == s2:
    print("True")

else:
    print("True")

# print(l)
# print(a)
         
