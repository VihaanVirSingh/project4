# Program to check if a number is an Armstrong number
num = int(input("Enter a number: "))

# Find the number of digits in the number
order = len(str(num))

# Calculate the sum of the digits raised to the power of order
sum_of_powers = sum(int(digit) ** order for digit in str(num))

# Check if the number is an Armstrong number
if num == sum_of_powers:
	print(f"{num} is an Armstrong number.")
else:
	print(f"{num} is not an Armstrong number.")