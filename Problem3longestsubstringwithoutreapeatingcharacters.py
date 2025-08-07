#s="abcabcbb"
#s="bbbbb"
#s= "pwwkew"
s="qrsvbspk"

max_len = 0
# length = 0
s_set = set()
l =0
r = 0 # length we had taken

for i in range(len(s)):
    while s[i] in s_set:
        s_set.remove(s[l])
        l=l+1
    if s[i] not in s_set:
        s_set.add(s[i])
        r = r+ 1
        max_len = max(max_len,r - l)
    


print(s_set)
print(max_len)


 
 