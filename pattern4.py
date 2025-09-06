num=4
for row in range(1,num+1):
    for sp in range(num-row):
        print(' ',end=' ')
    for st in range(2*row-1):
        print('*',end=' ')
    print()    
