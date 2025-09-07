# Armstrong Number Check

num = int(input("Enter a number: "))

# Convert number to string to count digits
order = len(str(num))

# Calculate sum of digits raised to the power of 'order'
sum_of_powers = sum(int(digit) ** order for digit in str(num))

if num == sum_of_powers:
    print(f"{num} is an Armstrong number")
else:
    print(f"{num} is NOT an Armstrong number")
