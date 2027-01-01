
# Find the smallest number in a list

# Get numbers from the user
numbers = input("Enter numbers: ").split()

# Assume the first number is the smallest
smallest = int(numbers[0])

# Compare each number
for i in numbers:
    if int(i) < smallest:
        smallest = int(i)

# Display the smallest number
print("Smallest number:", smallest)