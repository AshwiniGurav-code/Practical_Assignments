#Q1. wap to display value, type, and memory address of variables
#To disply Value of Variable
no1=10
print("Value of Variable no1 is : ",no1)

print("------------------------------")

#To display type of variable using type() function
no2=20
no3=3.14
name="Python"
print("type of no2 is : ",type(no2))
print("type of no3 is : ",type(no3))
print("type of name is : ",type(name))

print("------------------------------")

#To display memory address of variable using id() function
no4=30
no5=40
print("Memory address of no4 is : ",id(no4))
print("Memory address of no5 is : ",id(no5))

print("------------------------------")

#Output:
#C:\Users\Win-10\Desktop\Python>python Ass2-Q1.py
#Value of Variable no1 is :  10
#------------------------------
#type of no2 is :  <class 'int'>
#type of no3 is :  <class 'float'>
#type of name is :  <class 'str'>
#------------------------------
#Memory address of no4 is :  2964419642512
#Memory address of no5 is :  2964419642832
#------------------------------