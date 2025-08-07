#Input: 
# allowed = "ab"
# words = ["ad","bd","aaab","baa","badab"]
#Output: 2

# Input: 
allowed = "abc"
words = ["a","b","c","ab","ac","bc","abc"]
# Output: 7

#Input: 
# allowed = "cad"
# words = ["cc","acd","b","ba","bac","bad","ac","d"]
# Output: 4
 
 
j = 0
allowed_set = set(allowed)
for i in words:
    if all(char in allowed_set for char in i):
        j=j+1
     
print(j)
 