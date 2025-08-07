# s="bbbaaaba"
# t="aaabbbba"

s="egg"
t="add"

# s1 = set(s)
# t1 = set(t)
# print(s1)

a=set(zip(s,t))
b=len(set(s))
c=len(set(t))
print(len(a),b,c)