S='the quick brown fox jumps over lazy dog'
res=S.lower()
for asc in range(ord('a'),ord('z')+1):
    if chr(asc) not in res:
        print('Not Panagram')
        break
else:
    print('Panagram')
                     
    
