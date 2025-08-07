num = 19
 
#num= str(num)

 

def Sum(num):
    sum = 0
    for i in str(num):
        sum = sum + int(i)
    return sum

a=Sum(num)
 
while  a >= 10:
     a= Sum(a)

print(a)