with open('data3.txt','r') as fobj:
    count=0
    content=fobj.readlines()
    for line in content:
        line=line.strip('\n')
        for ch in line:
            print(ch)
