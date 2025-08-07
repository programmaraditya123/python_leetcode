#Input: 
words = ["leet","code"]
x = "e"
#Output: [0,1]

# Input:
#words = ["abc","bcd","aaaa","cbc"]
#x = "a"
# Output: [0,2]

# Input: 
# words = ["abc","bcd","aaaa","cbc"]
# x = "z"
# Output: []

#i=0 
l=[]

for i in range(len(words)):
    for j in words[i]:
        if x == j:
            l.append(i)
        

print(list(set(l)))
# for j in words[i]:
#      if x == j:
#           l.append(i)
#      else:
#           i = i+1


           