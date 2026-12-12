#Q4. What is the purpose of getsizeof()? 
#Why is memory size different for differet data types.

from sys import getsizeof


x=10
print("-------------------------------")
print(getsizeof(x))                #Memory size of integer
print("-------------------------------")
y=3.14
print(getsizeof(y))                #Memory size of float
print("-------------------------------")
lst=[1,2,3]
print(getsizeof(lst))              #Memory size of list
print("-------------------------------")


#OUTPUT:
#C:\Users\Win-10\Desktop\Python>python Ass2-Q4.py
#-------------------------------
#28
#-------------------------------
#24
#-------------------------------
#88
#-------------------------------