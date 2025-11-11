customer_ids = [45001, 10234, 78902, 33121, 90056, 55432, 11009, 67543, 22890]
target_id = 78902
non_existent_id = 12345

def linear_search(id_list, target):
    for i in range(len(id_list)):
        if id_list[i] == target:
            return f"Linear Search: Customer ID {target} found at index {i}."
    return f"Linear Search: Customer ID {target} not found."

print("--- Linear Search Results ---")
print(linear_search(customer_ids, target_id))
print(linear_search(customer_ids, non_existent_id))

# --- Binary Search requires a sorted list ---
sorted_customer_ids = sorted(customer_ids)

def binary_search(sorted_list, target):
    low = 0
    high = len(sorted_list) - 1

    while low <= high:
        mid = (low + high) // 2
        guess = sorted_list[mid]

        if guess == target:
            return f"Binary Search: Customer ID {target} found at index {mid}."
        elif guess < target:
            low = mid + 1
        else:
            high = mid - 1

    return f"Binary Search: Customer ID {target} not found."

print("\n--- Binary Search Results ---")
print(f"List used for Binary Search: {sorted_customer_ids}")
print(binary_search(sorted_customer_ids, target_id))
print(binary_search(sorted_customer_ids, non_existent_id))