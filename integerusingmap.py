def Bin(num,sum=0,place=1):
    while num!=0:
        rem=num%2
        sum=sum+rem*place
        num=num//2
        place=place*10
    return sum

for ele in map(Bin,range(50,101)):
    print(ele)
    
    
