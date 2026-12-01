#Datatypes
#Integer
n = 123
print(n) # 123   
print(type(n)) #<class 'int'>
a = 123        
a = 0b1011
b = 0o761
c = 0xF109
print(a) #123        
print(type(a)) # <class 'int'>
print(b)       #0b1011
print(type(b)) # <class 'int'>
print(c)         #0xF109
print(type(c)) # <class 'int'>

#Float
a = 12.34
b = 12.34e2
c = 12.34e-2
print(a, type(a)) # 12.34 <class 'float'>
print(b, type(b)) # 1234.0 <class 'float'>
print(c, type(c)) # 0.1234 <class 'float'>
a = 3 + 4j
b = 5j
c = 7j
print(a, type(a), type(a.real), type(a.imag)) # (3+4J) <class 'complex'> <class 'float'> <class 'float'>
print(b, type(b), type(b.real), type(b.imag)) # (0+5j) <class 'complex'> <class 'float'> <class 'float'>
print(c, type(c), type(c.real), type(c.imag)) # (0+7j) <class 'complex'> <class 'float'> <class 'float'>

#Bool
a = True
b = False
print(type(a))# <class 'bool'>
print(type(b))# <class 'bool'>
c = a + b 
print(c)# 1
print(type(c))# <class 'int'>

#NoneType
a = None
print(a)# None
print(type(a))# <class 'NoneType'>

#List
a = []
b = list() 
c = [1,2,3,4,5]

e = list((1,2,3,4,5))
f = list('rakesh')
g = list(range(1,6))
h = list({1,2,3,4})
i = list({1:'a', 2:'b', 3:'c'})
print(a, type(a))# <class 'list'>
print(b)# <class 'list'>
print(c)# [1, 2, 3, 4, 5]
 
print(e)# [1, 2, 3, 4, 5]
print(f)# ['r', 'a', 'k', 'e', 's', 'h']
print(g)# [1, 2, 3, 4, 5]
print(h)# [1, 2, 3, 4]
print(i)# ['a', 'b', 'c']

#Tuple
a = (1,2,3,4,5)
b = 1,2,3,4
c = True, 1, 3j, None
d = (5.6)
e = (1+3j)
f = (1)
g = (True)
h = (3j)
i = 1,
j = True,
k = 3j,
l = tuple() 

n = tuple([2,3,4])
o = tuple({4,5,6})
p = tuple({1:'a', 2:'b', 3:'c'})
q = tuple(range(1,6))
r = tuple('rakesh')
print(a, type(a))# <class 'tuple'>
print(b, type(b))# <class 'tuple'>
print(c, type(c))# <class 'tuple'>
print(d, type(d))# <class 'float'>
print(e, type(e))# <class 'complex'>
print(f, type(f))# <class 'int'>
print(g, type(g))# <class 'bool'>
print(h, type(h))# <class 'complex'>
print(i, type(i))# <class 'int'>
print(j, type(j))# <class 'bool'>
print(k, type(k))# <class 'complex'>
print(type(l))# <class 'tuple'>

print(n)# <class 'tuple'>
print(o)# <class 'tuple'>``
print(p)# <class 'tuple'>
print(q)# <class 'tuple'>
print(r)# <class 'tuple'>

#Set 
a = {}
b = set() 
c = {1,2,3,4}
d = {1,1,2,2,2,3,3,3,4,4,4,4}
h = {(1,2,3), 4, True} 
i = {'rakesh', 4, True}

k = set([1,2,2,3,3,3])
l = set((4,4,5,5,6,6))
m = set({1:'a', 1:'b', 1:'c'})
n = set('rraakkeesshh')
o = set(range(1,6))
print(a, type(a))# <class 'dict'>
print(b, type(b))# <class 'set'>
print(c)# {1, 2, 3, 4}
print(d)# {1, 2, 3, 4}
print(j)# {1, 2, 3, 4}
print(k)# {1, 2, 3}
print(l)# {4, 5, 6}
print(m)# {1, 2, 3}
print(n)# {'r', 'a', 'k', 'e', 's', 'h'}
print(o)

#Dict 
a = {}
b = dict() 
c = {1,2,3,4,5}
d = {1:'a', 2:'b', 3:'c', 4:'d'}
g = {'rakesh':'a', 2:'b'}
h = {(1,2,3):'a', 2:'b'}
i = {1:'a', 1:'b', 1:'c', 2:'x', 2:'y'}

# k = dict(1:'a', 2:'b')
l = dict({1:'a', 2:'b'})
m = dict([(1,2), [3,4], (5,6)])
n = dict( ((1,2),[3,4])) 
print(a, type(a))# <class 'dict'>
print(b, type(b))# <class 'dict'>
print(c, type(c))# <class 'set'>
print(d, type(d))# <class 'dict'>
print(e, type(e))# <class 'dict'>
print(f, type(f))# <class 'dict'>
print(g, type(g))# <class 'dict'>
print(h, type(h))# <class 'dict'>
print(i, type(i))# <class 'dict'>
print(j, type(j))# <class 'dict'>
print(k, type(k))# <class 'dict'>
print(l, type(l))# <class 'dict'>
print(m, type(m))# <class 'dict'>
print(n, type(n))# <class 'dict'>

#String
a = 'rakesh'
b = "rakesh"
c = '''r
a
k
esh'''
print(a, type(a))# <class 'str'>
print(b, type(b))# <class 'str'>
print(c, type(c))# <class 'str'>

#Range
a = range(5)
b = range(3,7)
c = range(3, 9, 2)
d = range(9,3,-1)


#Slicing
a = [4,1,2,3,5] 
print(a[:])# [4, 1, 2, 3, 5]
print(a[:3])# [4, 1, 2]
print(a[3:])# [3, 5]
print(a[1:4])# [1, 2, 3]
print(a[::2])# [4, 2, 5]
print(a[1::2])# [1, 3]
print(a[::-1])# [5, 3, 2, 1, 4]
print(a[-1:-4:-1])# [5, 3, 2]
print(a[-4:-1])# [1, 2, 3]
print(a[-4:])# [1, 2, 3, 5]
print(a[:-4])# [4]
print(a[-4:1])# []
print(a[-4:0])# []