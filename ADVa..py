
"""# Dectioneries

mylist={'name': 'abebe','age':23, 'Department':'software','school':'enginnering','batch':'bachlor'}
print(mylist)
#tuplrlist
foodlist=['banna','pissa','bergur','mango','egg']
print(foodlist)
# my tuple
mytuple=(37,789,89,56,546,234)
print(mytuple)
# myset
myset=set('Hello')
print(myset)
setA={35,678,4,5,2,32,3,12,54,67}
setB={35,4,5,6,7,89,9,23,32,34,54}
print(setA.union(setB))
print(setA.intersection(setB))
print(setA.difference(setB))
print(setA.symmetric_difference(setB))
# string
mystring='hello world brother'
print(mystring.split())
# iterools
from itertools imprt product
a=[6,7]
b=[4,7]
pro=product(a,b)
print(pro)
""
# this is lambda go on by this activity bro try try one day perfect so continue by this activity
add= lambda x,y:x+y
multiple= lambda x,y:x*y
divide= lambda x,y:x/y
print(add(1,2))
print(multiple(34,89))
print(divide(90,50))
def greeting():
    return ' hello mekonnnen donot come to calass by what proplem'
go =greeting()
print(go)
# this is the first method of return function
def guys(fname):# argument
    print(fname + 'software engineering')
    guys('mekonnen') # parameter
    guys('dawit')
    """
def root():
    yield 'mekonnen'
    yield 'dawit'
    yield 'kebede'
    yield 'aster'
    yield 'eyaale'
    book=root()
    print(next(book))
    print(next(book))
    print(next(book))
    print(next(book))
    print(next(book))






