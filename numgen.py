# print('hello world')

#1. Number Guessing Game

# Concepts: if-elif, loops, random, functions
# s guessing until correct
# Give hints: too high / too low

# 👉 Learn:

# While loops
# Conditional logic
# Function for checking guess
# Computer picks a random number
# User keep


# x=2
# while x<6 :
#     print('suraj jha')
#     x+=1

# i = 1
# while i < 6:
#   print(i)
#   if i == 3:
#     break
#   i += 1

# fruits=['apple','orange','beetroot']
# for x in fruits:
#   print(x)


# for x in 'banana':
#   print(x)


# Name=['anish','akshat','aashish']
# for x in Name:
#   if x=="akshat":

#     print(x)
# Generate number
# Start loop
# Take input
# Compare
# Give hint
# Repeat until correct

import random

secret=random.randint(1,100)
count=0
# print(secret)
while True :
    
    guess=int(input("guess a number between 1-100\n"))
    count+=1
    if guess>secret:
        print("Too High")
    elif guess<secret:
        print("Too Low")
    else:
        print("The number is matched")
    break
    
if count==3 :
    print('Task Completed!!')


        
