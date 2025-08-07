# Example 1:

# Input: 
#s = "(()"
# Output: 2
# Explanation: The longest valid parentheses substring is "()".
# Example 2:

# Input: 
s = ")()())"
# Output: 4
# Explanation: The longest valid parentheses substring is "()()".
# Example 3:

# Input: 
#s = ""
# Output: 0
#s ="()(()"

S = [-1]
l = 0
#max_len = 0

# for i in s:
#     if len(S) == 0 and i == ")":
#         continue
#     elif i == '(':
#         S.append(i)
#     elif i == ')':
#         S.pop()
#         l = l+2
#     max_len = max(max_len,l)
        

# print(max_len)

for i in range(len(s)):
    if s[i] == "(":
        S.append(i)
    else:
        S.pop()
        if len(S) > 0:
            l = max(l,i-S[-1])
        else:
            S.append(i)


# print(S)
# print(len(S))
# print(S[-1])
print(l)
