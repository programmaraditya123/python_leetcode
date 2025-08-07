num1 = "24123"
num = list(map(int,num1))
 

odd_sum=sum(num[0::2])
even_sum=sum(num[1::2])

print(odd_sum==even_sum)

 
    