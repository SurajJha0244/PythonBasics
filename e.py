print('Welcome to Electricity Authority')
unit=int(input("Enter the unit consumed\n"))
#Write a Python program to calculate the electricity bill using basic if-else statements. The billing rules are as follows:

# For the first 100 units, the cost is Rs. 5 per unit
# For the next 100 units (101–200), the cost is Rs. 7 per unit
# For any units above 200, the cost is Rs. 10 per unit

# The program should:

# Take the number of units consumed as input from the user
# Calculate the total bill based on the above conditions
# Display the total electricity bill

if unit<=100:
    amount=unit*5
    print(f"amount of electricity bill is {amount}")
elif unit>100 and unit<=200:
    amount=unit*7
    print(f"amount of electricity bill is {amount}")
else:
    amount=unit*10
    print(f"amount of electricity bill is {amount}")    

    