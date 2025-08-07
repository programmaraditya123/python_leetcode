Strs = ["flower","flow","flight"]

l=sorted(Strs,key=len) 
pref = l[0]
pref_len = len(pref)

 

for s in l[1:]:
    while pref != s[0:pref_len]:
        pref_len = pref_len - 1
        if (pref_len == 0):
            print("empty")

        pref = pref[0:pref_len]
print(pref)
 
 

