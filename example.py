#examples of datatypes
a= 10
b="preeti"
c = 10.77
print(type(a))
print(type(b))
print(type(c))
# numbers
a=5
print("the type of a is:",type(a)) 
b=4085.478
print("the type of b is:",type(b))
c=1+3j
print("the type of c is:",type(c))
# string
str1 = "Hello Python"
str2 = "How are you?"
print(str1[0:2])
print(str1[4])
print(str1*2)
print(str1+str2)
# list
list1=[1,"hi","python",2]
print(list1)
print(list1[3:])
print(list1[0:2])
print(list1+list1)
print(list1*3)
#tuple
tup=("hi","python",2)
print(type(tup))
print(tup[1:])
print(tup[0:1])
print(tup+tup)
print(tup*3)
#t[2]="hi" ----------NameError: name 't' is not defined
#dictionary
d={1:"Preeti",2:"Parkh",3:"john",4:"jimmy"}
print(d)
print("1st nameis:" +d[1])
print("1st nameis:" +d[4])
print(d.keys())
print(d.values())
# boolean
print(type(True))
print(type(False))
#print(false)-----------NameError: name 'false' is not defined.
#set
set1=set()
set2={'preeti','parkh',2,3}
print(set2)
set2.add(10)
print(set2)
set2.remove(3)
print(set2)