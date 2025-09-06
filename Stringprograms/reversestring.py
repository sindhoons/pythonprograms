'''S='sindhoo'
rev=''
for ind in range(len(S)-1,-1,-1):
    rev=rev+S[ind]
print(rev)'''

'''S='pranay'
for ind in range(len(S)//2):
    if S[ind]!= S[-ind-1]:
        print('Not palindrome')
        break
else:
    print('Palindrome')'''

'''S='the quick brown fox jumps over lazy dog'
result=S.lower()
for asc in range(ord('a'),ord('z')+1):
     if chr(asc) not in result:
        print('Not panagram')
        break
else:
    print('Panagram')'''

'''S1='silent'
S2='listen'
if len(S1)==len(S2):
    for ch in S1:
        if ch not in S2 or S1.count(ch)!=S2.count(ch):
            print('Not Anagram')
            break
    else:
        print('Anagram')
else:
    print('Not possible')'''

'''S='sindhoo'
res=''
for ch in S:
    if ch not in res:
        res=res+ch
print(res)'''        

'''S='pranay13'
count=0
for ch in S:
    if '0'<=ch<='9':
        count+=1
print(count)'''

'''S='Sindhoo'
count=0
for ch in S:
    if 'a'<=ch<='z':
        count=count+1
print(count)'''

'''S='Pranay'
count=0
for ch in S:
    if 'a'<=ch<='z' or 'A'<=ch<='Z':
        count+=1
print(count)'''


'''S='Sindhoo_NS@17'
count=0
for ch in S:
    if not('a'<=ch<='z' or '0'<=ch<='9' or 'A'<=ch<='Z'):
        count=count+1
print(count) '''

'''S='Hello World'
res=''
for ch in S:
    if 'a'<=ch<='z':
        res=res+chr(ord(ch)-32)
    else:
         res=res+ch
print(res)'''

S='hello world'
res=''
for ch in S:
    if 'A'<=ch<='Z':
        res=res+chr(ord(ch)+32)
    else:
        res=res+ch
print(res)        
           


