#Q.3 What does the id() function return? 
#Is the value returned by id() same for two variables holding the same value? Explain with example.

a = 10
b = 10
print("------------------------------")
print(id(a))                #Same memory address
print(id(b))                #Same memory address

#Python reuses immutable objects 
#Both variables points to same object in memory
print("------------------------------")

a = [10]
b = [10]
print(id(a))                #Different memory address
print(id(b))                #Different memory address

#Lists are mutable
#Separate memory is allocated for each variable
print("------------------------------")

#OUTPUT:
#C:\Users\Win-10\Desktop\Python>python Ass2-Q3.py   
#------------------------------
#2207485329936
#2207485329936
#------------------------------
#2207486498752
#2207486669568
#------------------------------

#So the answer according to output is value returned by id() function is depend upon whether we are using this function on Variable or on list.
#The value returned by id() function is same for two variables holding the same
#The value returned by id() function is different for mutable lists.
