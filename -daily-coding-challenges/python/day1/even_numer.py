
# Program: Check Whether a Number Is Even or Odd

# Get an integer input from the user
num = int(input("Enter a number: "))

# Check whether the number is divisible by 2
if num % 2 == 0:
    # If the remainder is 0, the number is even
    print("Even Number")
else:
    # If the remainder is not 0, the number is odd
    print("Odd Number")
