from itertools import permutations
s="Aditya"

string = ""
 

p =permutations(s)
for i in p:
    print(''.join(i))
 