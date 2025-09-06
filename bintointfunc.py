def Integer(num,power):
    if num==0:
        return 0
    return (num%10)*(2**power)+Integer(num//10,power+1)

num=1110
power=0
print(Integer(num,power))
