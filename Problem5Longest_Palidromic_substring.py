# Example 1:
# Input:
s = "babad"
# Output: "bab"
# Explanation: "aba" is also a valid answer.

# Example 2:
# Input:
#s = "cbbd"
# Output: "bb"
#s ="ac"
#s ="vvgogaewginhopuxzwyryobjjpieyhwfopiowxmyylvcgsnhfcnogpqpukzmnpewavoutbloyrrhatimmxfqmcwgfebuoqbbgvubbkjfvxivjfijlpvtsnhagzfptahhyojwzamayoiegkenycnkxzkambimhdykdcxyyfjnvztzypmfczdhhnkmfuvgkhzbwmjznykkagqdrueohgcmeidjqsvfugcioeduohprjtfdmtzosnhoiganffarokxjifzzxhixdzycwfheqqegduzwtiacmdhqfmxhazcxsqyrvrihfqzjxvawdeandnwgjlquvzadruiqmcsgibglhicsvzqknztqpkiihdoisxipkourentfvrltieihiktgzswtgcmmlfrjifqinhrbplbsgswqlbjkyxjwoshsvxlhlpgzwbmxzwaemtowcxwourjwmmwjruowxcwotmeawzxmbwzgplhlxvshsowjxykjblqwsgsblpbrhniqfijrflmmcgtwszgtkihieitlrvftneruokpixsiodhiikpqtznkqzvscihlgbigscmqiurdazvuqljgwndnaedwavxjzqfhirvryqsxczahxmfqhdmcaitwzudgeqqehfwcyzdxihxzzfijxkoraffnagiohnsoztmdftjrphoudeoicgufvsqjdiemcghoeurdqgakkynzjmwbzhkgvufmknhhdzcfmpyztzvnjfyyxcdkydhmibmakzxkncynekgeioyamazwjoyhhatpfzgahnstvpljifjvixvfjkbbuvgbbqoubefgwcmqfxmmitahrryolbtuovawepnmzkupqpgoncfhnsgcvlyymxwoipofwhyeipjjboyrywzxupohnigweagogvv"


def move_around(l,r):
    while l >= 0 and r < len(s) and s[l] == s[r]:
        l = l-1
        r = r+1
    return s[l+1:r]

lon = ""

if len(s) <=1:
    print(s)

for i in range(len(s)):
    odd = move_around(i,i)
    if len(odd) > len(lon):
        lon = odd
    
    even = move_around(i,i+1)
    if len(even) > len(lon):
        lon = even

print(lon)

























































































 
# max_len = 0
# S=""

# if len(s) <= 1:
#     print(s)
# sub_strings =set()
# for i in range(len(s)):
#     for j in range(i+1,len(s) +1):
#         sub_strings.add(s[i:j])

# for x in sub_strings:
#     if x == x[::-1] and len(x) > max_len:
#         max_len = max(len(x),max_len)
#         S=x

# print(S)
# print(max_len)
# print(sub_strings)

#def palindrome(left,right):




