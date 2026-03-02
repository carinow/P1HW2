# Name: Wayne Carino
# Date: 3/1/2026
# Assignment: P1HW2
# Description: Create a program that allows the user to enter values to calculate and display travel expenses.

print ("This program calculates and displays travel expenses")

budget = int ( input ("Enter Budget: ") )
location = input ("Enter your travel destination: ")
gas = int ( input ("How much do you think you will spend on gas? ") )
accommodation = int ( input ("Approximately, how much will you need for accomodations/hotel? ") )
food = int ( input ("Last, how much do you need for food? ") )

print ("----- Travel Expenses -----")
print ("Location:", location)
print ("Initial Budget:", budget)
print ()
print ("Fuel:", gas)
print ("Accomodation:", accommodation)
print ("Food:", food)
print ()
print ("Remaining Balance:", budget - (gas + accommodation + food) )

# Pseudocode:

# Display "This program calculates and displays travel expenses"

# Ask the user to enter their budget
# Store the budget amount

# Ask the user to enter their travel destination
# Store the location

# Ask the user how much they will spend on gas
# Store the gas amount

# Ask the user how much they will spend on accommodation
# Store the accommodation amount

# Ask the user how much they will spend on food
# Store the food amount

# Display "----- Travel Expenses -----"

# Display the location
# Display the initial budget

# Leave a blank line

# Display the gas cost
# Display the accommodation cost
# Display the food cost

# Leave a blank line

# Calculate total expenses (gas + accommodation + food)

# Calculate remaining balance (budget - total expenses)

# Display the remaining balance