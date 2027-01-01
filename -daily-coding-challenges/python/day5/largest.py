# Find the largest number

numbers = input("Enter numbers: ").split()
largest = int(numbers[0])

# Compare each element with the current largest number
for i in numbers:
    if int(i) > largest:
        largest = int(i)

# Display the largest number
print("Largest number:", largest)