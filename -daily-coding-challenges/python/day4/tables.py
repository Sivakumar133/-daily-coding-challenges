# Multiplication Table Program

n = int(input("Enter a number: "))

# Print multiplication table
for i in range(1, 11):
    print(n, "x", i, "=", n * i)