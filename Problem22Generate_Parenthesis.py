#from itertools import permutations

# Input:
#n = 3
# Output: ["((()))","(()())","(())()","()(())","()()()"]
# Example 2:

# Input: 
n = 1
# Output: ["()"]








































# if n==1:
#     print(["()"])
# s=[]
# def generate_paren(n):
#     return "(" *n + ")" *n
# string =generate_paren(n)

# p = permutations(string[1:-1])
# for i in set(p):
#     if i[0] == ")" and i[1] ==")":
#         continue
#     else:
#         s.append(str("("+"".join(i)+")"))
    
# print(string)
# print(p)
# #print(a)
# print(s)