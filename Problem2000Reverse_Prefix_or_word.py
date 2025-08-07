# Example 1:

# Input:
# word = "abcdefd"
# ch = "d"
# Output: "dcbaefd"
# Explanation: The first occurrence of "d" is at index 3. 
# Reverse the part of word from 0 to 3 (inclusive), the resulting string is "dcbaefd".
# Example 2:

# Input: 
# word = "xyxzxe"
# ch = "z"
# Output: "zxyxxe"
# Explanation: The first and only occurrence of "z" is at index 3.
# Reverse the part of word from 0 to 3 (inclusive), the resulting string is "zxyxxe".
# Example 3:

# Input: 
word = "abcd"
ch = "z"
# Output: "abcd"
# Explanation: "z" does not exist in word.
# You should not do any reverse operation, the resulting string is "abcd".

# S=[]
if ch not in word:
        print(word)
string = ""
j=0
for i in range(len(word)):
    if word[i] == ch:
        j=i
        break
    else:
        string = string + word[i]

# print(S)
print(string[::-1])
print(j)
print(ch+string[::-1]+word[j+1:])