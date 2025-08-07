s = "abcd"

sub_strings =set()
for i in range(len(s)):
    for j in range(i+1,len(s) +1):
        sub_strings.add(s[i:j])

print(sub_strings)
