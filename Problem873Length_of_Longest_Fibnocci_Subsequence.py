from collections import defaultdict
# Example 1:

# Input: 
arr = [1,2,3,4,5,6,7,8]
# Output: 5
# Explanation: The longest subsequence that is fibonacci-like: [1,2,3,5,8].
# Example 2:

# Input: 
#arr = [1,3,7,11,12,14,18]
# Output: 3
# Explanation: The longest subsequence that is fibonacci-like: [1,11,12], [3,11,14] or [7,11,18].
# c = 1
# for i in range(len(arr)):
#     for j in range(i+1,len(arr)-i):
#         if arr[i] + arr[j] in arr:
#             c = c+1
#             break
# print(c)

index = {num: i for i , num in enumerate(arr)}
dp = defaultdict(lambda:2)
max_len  = 0

for k in range(len(arr)):
    for j in range(k):
        i = index.get(arr[k] - arr[j],None)
        if i is not None and i<j:
            dp[j,k] = dp[i,j]+1
            max_len = max(max_len,dp[j,k])

print(max_len if max_len >= 3 else 0)