'''num=5
sum=0
for i in range(1,num+1):
    sum=sum+i
print(sum)'''


'''num1=5
num2=10
sum=0
for i in range(num1,num2+1):
    sum=sum+i
print(sum) '''

'''num1=int(input())
num2=int(input())
num3=int(input())
if num1>num2:
    if num1>num3:
        print(f'{num1} is highest')
    else:
        print(f'{num3} is highest')
else:
    if num2>num3:
        print(f'{num2} is highest')
    else:
        print(f'{num3} is highest')'''


'''year=int(input('Enter the year'))
if (year%400==0) or (year%4==0 and year%100!=0):
    print('Leap year')
else:
    print('Not leap year')'''

'''num=15
count=0
for val in range(1,num+1):
    if num%val==0:
        count=count+1
if count>2:
    print('Not prime')
else:
    print('Prime')'''

'''num1=3
num2=8
for val1 in range(num1,num2+1):
    for val2 in range(2,val1):
        if val1%val2==0:
            break
    else:
        print(val1)'''


'''num=456
sum=0
while num!=0:
    dig=num%10
    sum=sum+dig
    num=num//10
print(sum)'''

'''num=421
result=0
while num!=0:
    dig=num%10
    result=result*10+dig
    num=num//10
print(result)'''


num=232
dup=num
result=0
while num!=0:
    dig=num%10
    result=result*10+dig
    num=num//10
if result==dup:
    print('Palindrome')
else:
    print('Not palindrome')
    
              
   
              
     
    
