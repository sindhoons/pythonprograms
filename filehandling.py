with open('data13.txt','r') as fobj:
   count=0
   content=fobj.readlines()
   for line in content:
       line=line.strip('\n')
       for ch in line:
           if ch[0] in 'aeiouAEIOU':
               print(ch)
