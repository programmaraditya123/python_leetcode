# Example 1:

# Input: 
# n = 1
# k = 3
# Output: "c"
# Explanation: The list ["a", "b", "c"] contains all happy strings of length 1. The third string is "c".
# Example 2:

# Input: 
n = 1
k = 4
# Output: ""
# Explanation: There are only 3 happy strings of length 1.
# Example 3:

# Input: n = 3, k = 9
# Output: "cab"
# Explanation: There are 12 different happy string of length 3
#  ["aba", "abc", "aca", "acb", "bab", "bac", "bca", "bcb", "cab", "cac", "cba", "cbc"]. You will find the 9th string = "cab"

def happy_strings(n):
    def backtrack(current):
        if len(current) == n:
            hapy_stri.append(current)
            return

        for letter in "abc":
            if not current or current[-1] != letter:
                backtrack(current+letter)
    hapy_stri = []
    backtrack("")
    return hapy_stri
 
a = happy_strings(n)
a.sort(key=str.lower)
 
if len(a) == k:
    print(a[k-1])
else:
    print("")