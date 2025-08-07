haystack ="sadbutsad"
needle =  "sad"
# haystack = "hello"
# needle = "ll"

index=  len(haystack) - len(needle) +1
occ = []

gap = len(needle) 
for i in range(index):
    if(needle[0:] == haystack[i:i+gap]):
        occ.append(i)
        print("True")
    else:
        print("False")
print(occ)  
if(occ == []):
    print("False")
else:
    print(occ[0])  
# i=0
# print(needle[0:])
# print(haystack[i:i+3])
# print(needle[0:] == haystack[i:i+3])

# def strStr(self, haystack, needle):
#         index=  len(haystack) - len(needle) +1
#         occ = []
#         gap = len(needle) + 1

 
#         for i in range(index):         
#             if(needle[0:] == haystack[i:i+gap]):
#                 occ.append(i)
  
#         if(occ == []):
#             return -1
#         else:
#             return occ[:1]

# strStr("sadbutsad","sad")