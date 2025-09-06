L=[4,2,5,3,6,7]
target=6
for ind1 in range(0,len(L)-1):
    for ind2 in range(ind1+1,len(L)):
        if L[ind1]+L[ind2]==target:
            print(L[ind1],L[ind2])
