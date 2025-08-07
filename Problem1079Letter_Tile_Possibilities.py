from itertools import permutations
# Example 1:
# Input: 
#tiles = "AAB"
s = "AAB"
# Output: 8
# Explanation: The possible sequences are "A", "B", "AA", "AB", "BA", "AAB", "ABA", "BAA".
# Example 2:
# Input: 
#tiles = "AAABBC"
#s = "AAABBC"
# Output: 188
# Example 3:
# Input: tiles = "V"
# Output: 1

# a = list(permutations(tiles))
# print(a)
sub_strings =list()
# for i in range(len(s)):
#     for j in range(i+1,len(s) +1):
#         sub_strings.add(s[i:j])


p=permutations(s)
for i in p:
    d = ''.join(i)
    sub_strings.append(d)


 
a = set(sub_strings)
print(a)
for j in a:
    print(j)
 