def Even(num):
    if num==0:
        return 0
    dig=num%10
    if dig%2==0:
        return dig+Even(num//10)
    else:
        return Even(num//10)
num=4234
print(Even(num))
 ////
