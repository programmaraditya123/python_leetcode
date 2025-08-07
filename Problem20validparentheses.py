#it can be implemented using stack

# s="]"
# S=[]
# # print(S[-1])
# for i in s:
#     if(i == '('):
#         S.append(i)
#     if (i == ')' and S[-1] == '('):
#         S.pop()
#     if(i == '['):
#         S.append(i)
#     if (i == ']' and S[-1] == '['):
#         S.pop()
#     if(i == '{'):
#         S.append(i)
#     if (i == '}' and S[-1] == '{'):
#         S.pop()
 
# if (S==[]):
#     print("True")
# else:
#     print("False")

s="()}"
S=[]
for i in s:
    if(i == '('):
        S.append(i)
    elif (i == ')'):
        
        if S and S[-1] == "(":
            S.pop()
             
        else:
            print("False")
            break

    elif(i == '['):
        S.append(i)
    elif (i == ']'):
        if S and S[-1] == '[':
            S.pop()
        else:
            print("False")
            break

    elif(i == '{'):
        S.append(i)
    elif (i == '}'):
        if S and  S[-1] == '{':
            S.pop()
             
        else:
            print("False")
            break
 
if (S==[]):
    print("True")
else:
    print("False")
