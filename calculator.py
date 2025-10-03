"""
Restaurant Tip Calculator
Calculates tip amount and total bill for restaurant dining
"""

# Declare and initialize variables
restaurant_name = "Sunset Bistro"
bill_amount = 85.50  # Bill amount in dollars
tip_percentage = 18  # Tip percentage
number_of_people = 4

# Calculate tip and total
tip_amount = bill_amount * (tip_percentage / 100)
total_with_tip = bill_amount + tip_amount

# Calculate per person costs
cost_per_person = total_with_tip / number_of_people

# Concatenate strings for header
header = "*** " + restaurant_name + " - Tip Calculator ***"
divider = "-" * len(header)

# Write output to screen
print()
print(header)
print(divider)
print()
print(f"Bill Amount:        ${bill_amount:.2f}")
print(f"Tip Percentage:     {tip_percentage}%")
print(f"Tip Amount:         ${tip_amount:.2f}")
print()
print(divider)
print(f"TOTAL:              ${total_with_tip:.2f}")
print(divider)
print()

# Display split information
split_message = "Split between " + str(number_of_people) + " people:"
print(split_message)
print(f"Each person pays:   ${cost_per_person:.2f}")
print()

# Calculate different tip percentages for comparison
tip_15 = bill_amount * 0.15
tip_20 = bill_amount * 0.20
tip_25 = bill_amount * 0.25

# More string concatenation
comparison = "Tip Comparison: 15% = $" + f"{tip_15:.2f}" + ", 20% = $" + f"{tip_20:.2f}" + ", 25% = $" + f"{tip_25:.2f}"
print(comparison)
print()
