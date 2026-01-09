>>> ls
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
    ls
NameError: name 'ls' is not defined
>>> f = open('chai.py')
>>> f.readline()
'import time\n'
>>> f.readline()
'print("chai is here")\n'
>>> f.readline()
'username = "sneha"\n'
>>> f.readline()
'print(username)\n'
>>> f.readline()
'\n'
>>> f.readline()
''
>>> f.readline()
''
>>> f = open('chai.py')
>>> f.__next__()
'import time\n'
>>> f.__next__()
'print("chai is here")\n'
>>> f.__next__()
'username = "sneha"\n'
>>> f.__next__()
'print(username)\n'
>>> f.__next__()
'\n'
>>> f.__next__()
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
    f.__next__()
    ~~~~~~~~~~^^
StopIteration
>>> for lines in open(chai.py)
  File "<stdin>", line 1
    for lines in open(chai.py)
                              ^
SyntaxError: expected ':'
>>> for lines in open(chai.py):
...
  File "<stdin>", line 2
    
    ^
IndentationError: expected an indented block after 'for' statement on line 1
>>> for lines in open(chai.py):
...     print(lines)
... 
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
    for lines in open(chai.py):
                      ^^^^
NameError: name 'chai' is not defined
>>> for lines in open('chai.py'):
...     print(lines)
... 
import time

print("chai is here")

username = "sneha"

print(username)


f = open('chai.py')
>>> while True:
...     line = f.readline()
...     if not line : break
...     print(line, end='')
... 
import time
print("chai is here")
username = "sneha"
print(username)>>> 
>>> test = "hitesh"
>>> if not test:
...     print("chai")
... 
>>> test = ""
>>> if not test:
...     print("chai")
... 
chai
>>> myList = [1,2,3,4]
>>> 
>>> I = iter(myList)
>>> I
<list_iterator object at 0x100ae8100>
>>> I.__next__()
1
>>> I
<list_iterator object at 0x100ae8100>
>>> I.__next__()
2
>>> I
<list_iterator object at 0x100ae8100>
>>> I.__next__()
3
>>> I
<list_iterator object at 0x100ae8100>
>>> I.__next__()
4
>>> I.__next__()
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
    I.__next__()
    ~~~~~~~~~~^^
StopIteration

>>> f = open('chai.py')
>>> iter(f) is f
True
>>> iter(f) is f.__iter__()
True
>>> myNewList = [1,2,3]
>>> iter(myNewList) is myNewList
False
>>> D = {'a' : 1, 'b': 2}
>>> for key in D.keys():
...     print(key)
... 
a
b
>>> I = iter(D)
>>> I
<dict_keyiterator object at 0x10173c270>
>>> next(I)
'a'
>>> next(I)
'b'
>>> next(I)
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
    next(I)
    ~~~~^^^
StopIteration
>>> 
>>> 
>>> 
>>> range(5)
range(0, 5)
>>> R = range(5)
>>> r
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
    r
NameError: name 'r' is not defined. Did you mean: 'R'?
>>> R
range(0, 5)
>>> I = iter(R)
>>> next(I)
0
>>> next(I)
1
>>> next(I)
2
>>> next(I)
3
>>> next(I)
4
>>> next(I)
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
    next(I)
    ~~~~^^^
StopIteration
>>> 