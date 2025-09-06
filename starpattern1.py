Python 3.13.3 (tags/v3.13.3:6280bb5, Apr  8 2025, 14:47:33) [MSC v.1943 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> num=5
>>> for row in range(num,0,-1):
...     for col in range(1,row+1):
...         print('*',end=' ')
...     print()
... 
...     
* * * * * 
* * * * 
* * * 
* * 
* 

>>> num=5
>>> for row in range(1,num+1):
...     fonum=5
... 
...     
>>> 
>>> 
>>> num=5
>>> spaces=num-1
>>> stars=1
>>> for row in range(1,num+1):
...     for sp in range(spaces):
...         print(' ',end=' ')
...     for st in range(stars):
...         print('*',end=' ')
...     print()
...     stars=stars+1
