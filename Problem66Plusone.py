#Input: 
digits = [1,2,3]
#Output: [1,2,4]

#Input: 
# digits = [4,3,2,1]
#Output: [4,3,2,2]

#Input:
# digits = [9]
#Output: [1,0]

o=[]
s=""
for i in digits:
     s= s + str(i)

S = int(s) + 1
a=str(S)
for j in a:
     j = int(j)
     o.append(j)
     
print(s)
print(S)
print(o)
 