Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#Operators
#Arithmetic
a=4
b=6
print(a+b)
10
print(a-b)
-2
print(a*b)
24
print(a//b)
0
print(a/b)
0.6666666666666666
print(a**b)
4096
print(a%b)
4
#Assignment
a=2
b=4
a+=b
b
4
a-=b
b
4
a*=b
b
4
a//=b
b
4
a/=b
b
4
a**=b
b
4
a%=b
b
4
#Comparision
a=4
b=6
a<b
True
b>a
True
a<=b
True
a>=b
False
a!=b
True
a==b
False
#Logical
a=5
b=8
a<b and b>a
True
a<=b and b>=b
True
a!=b and a==b
False
a<b or b>a
True
a<=b or b>=a
True
a!=b or b==a
True
not True
False
not False
True
#Identify
a=7
if type(a) is int
SyntaxError: expected ':'
#Identify
a=7
if type(a) is int:
    print("True")

...     
True
>>> if type(a) is not int:
...     print("False")
... 
...     
>>> #Membership
...     
>>> #Membership
...     
>>> #Membership
...     
>>> a=1,2,3,4,5,6,7,8,9,10
>>> if 10 in a
SyntaxError: expected ':'
>>> #Membership
>>> a=1,2,3,4,5,6,7,8,9,10
>>> if 10 in a:
...     print(10)
... 
...     
10
>>> if 20 not in a:
...     print(20)
... 
...     
20
