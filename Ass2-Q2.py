#Ass-2-Q2.py
#What is the difference between a=10, b=10 and a=[10], b=[10]. Explain using id().
a=10
b=10
print("------------------------------")
print(id(a))                #Same memory address
print(id(b))                #Same memory address

#Python reuses immutable objects 
#Both variables points to same object in memory
print("------------------------------")

a=[10]
b=[10]

print(id(a))                #Different memory address
print(id(b))                #Different memory address

#Lists are mutable
#Separate memory is allocated for each variable
print("------------------------------")

#OUTPUT:
#C:\Users\Win-10\Desktop\Python>python Ass2-Q2.py
#------------------------------
#2420009730576
#2420009730576
#------------------------------
#2420014897088
#2420015067904
#------------------------------