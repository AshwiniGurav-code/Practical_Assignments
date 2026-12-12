#Q.7 Why does the input() function always `return a string`? 
#How can you convert it into other data types?
#Ans: Bydefault , the input() function always returns a string becuase it is designed to read user input as text. 
#This allows for flexibility in handling various types of input, as strings can be easily manipulated and converted into other data types as needed.
#By using Type Casting we can change or convert any data type into other data type at run time iitself.
#e.g.:
print("Enter First Number : ")
No1 = int(input())                  #TypeCasting

print("Enter Second Number : ")
No2 = int(input())                  #TypeCasting

Ans = No1 + No2

print("Addition is : ",Ans)

