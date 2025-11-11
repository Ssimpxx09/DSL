def bubble_sort(salaries):
    """
    Sorts a list of salaries in ascending order using the Bubble Sort algorithm.

    Args:
        salaries (list): A list of floating-point numbers representing salaries.

    Returns:
        list: The sorted list of salaries.
    """
    n = len(salaries)
    # Traverse through all list elements
    for i in range(n):
        # Last i elements are already in place
        for j in range(0, n - i - 1):
            # Traverse the list from 0 to n-i-1
            # Swap if the element found is greater than the next element
            if salaries[j] > salaries[j + 1]:
                salaries[j], salaries[j + 1] = salaries[j + 1], salaries[j]
    return salaries

# Sample employee salaries (floating-point numbers)
employee_salaries = [
    55000.50, 82000.75, 41000.00, 120000.90, 68000.25,
    95000.00, 77000.10, 49000.60, 150000.00, 52000.30,
    110000.00, 99000.50
]

print("--- Original Salaries ---")
print(employee_salaries)
print("-" * 35)

# 1. Sort the salaries using Bubble Sort (ascending order)
sorted_salaries_asc = bubble_sort(employee_salaries)

print("--- Salaries Sorted (Ascending - Bubble Sort) ---")
# Displaying the sorted list
print(sorted_salaries_asc)
print("-" * 35)

# 2. Display the top 5 highest salaries

# Since the list is sorted in ASCENDING order, the highest salaries are at the END of the list.
# We need to slice the last 5 elements of the list.

# To get the top 5, we slice from index -5 to the end.
top_5_highest = sorted_salaries_asc[-5:]

# The top 5 are currently in ascending order (smallest to largest of the top 5),
# so we reverse them for a standard "Highest to Lowest" display.
top_5_highest.reverse()

print("--- Top 5 Highest Salaries ---")
# The variable 'top_5_highest' now contains the 5 largest numbers from the list
# and is arranged in descending order.
for i, salary in enumerate(top_5_highest):
    print(f"Rank {i+1}: ${salary:,.2f}")
print("-" * 35)