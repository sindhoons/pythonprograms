num=5
spaces=num-1
stars=1
for row in range(1,num+1):
    for sp in range(spaces):
        print(' ',end='')
    for st in range(stars):
        if st==0:
            print('*',end='')
        else:
             print('',end='')

            
