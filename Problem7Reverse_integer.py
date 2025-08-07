# Example 1:

# Input:
#x = 123
# Output: 321
# Example 2:

# Input: 
#x = -123
# Output: -321
# Example 3:

# Input: 
#x = 120
# Output: 21
x =153423646

h = -2147483648
# if x[::-1] < h or x[::-1] > abs(h):
#     print(0)

if x < 0:
    x= abs(x)
    st = str(x)
    s=st[::-1]
    s1 = -1 *int(s)
    if s1 < h:
        print(0)
    else:
        print(s1)
else:
    st = str(x)
    s = st[::-1]
    s1 = int(s)
    if s1 > abs(h):
        print(0)
    else:
        print(s1)


# x= abs(x)
 
# st = str(x)

# s =st[::-1]
# print(int(s))