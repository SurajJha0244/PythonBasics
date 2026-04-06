print('hello world')


#drawing a shape:
print('    / |')
print('   /  |')
print('  /   |')
print(' /    |')
print('/_____|')

#indentation in python:
x=5
if x>2:
 print('x is equal to 5');


#vairables in python
x=2
print(x)
x='mobile'
print(x)

#casting in variables
# 
x='hello world'
print(x)
print(type(x))


#Multiword variables name 

#camel case
myVariableName="ana"
print(myVariableName)

#pascal Case
MyVariableName="ana"
print(MyVariableName)

#Sanke case
my_variables_name="ana"
print(my_variables_name)

#unpack a collection
fruits=["apple","banana","orange"]
x,y,z=fruits
print(x,y,z)


#Global Variables
x = "awesome"
x=5

def myfunc():
  print("Python is " , x)

myfunc()
