#Sum and Average Calculator
# Ask the user how many numbers they want to enter
n = int(input("How many numbers? "))

# Initialize sum to 0
total_sum = 0

# Loop to take 'n' numbers as input
for i in range(1, n + 1):
    
    # Taking input from user
    num = int(input("Enter number " + str(i) + ": "))
    
    # Add the number to total sum
    total_sum += num
    
    # For the first number, assign it as maximum and minimum
    if i == 1:
        maximum = num
        minimum = num
    else:
        # Check for maximum value
        if num > maximum:
            maximum = num
        
        # Check for minimum value
        if num < minimum:
            minimum = num

# Calculate average
average = total_sum / n

# Display the results
print("Sum:", total_sum)
print("Average:", average)
print("Maximum:", maximum)
print("Minimum:", minimum)