M=[[5,6,7],[8,9,10],[3,2,1]]
res=[]
for ind1 in range(len(M)-1,-1,-1):
   line=[]
   for ind2 in range(len(M[0])-1,-1,-1):
       line.append(M[ind1][ind2])
   res.append(line)
print(res)                     
