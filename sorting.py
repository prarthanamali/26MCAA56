# ================================================================
# PROJECT: SEVA KENDRA BANK
# MODULE: CUSTOMER SORTING ALGORITHMS
# Algorithms:
# 1. Merge Sort
# 2. Quick Sort
# ================================================================

def get_sort_value(customer, key):
    """
    Helper function to safely extract and format comparison value
    from a customer dictionary based on the selected key.
    """
    val = customer.get(key, '')
    if key == 'account_number':
        try:
            return int(val)
        except (ValueError, TypeError):
            return str(val)
    elif key == 'balance':
        try:
            return float(val)
        except (ValueError, TypeError):
            return 0.0
    elif key == 'name':
        return str(val).lower()
    return str(val)


# -------------------------------------------------------------
# 1. MERGE SORT
# Divides the list into two halves, recursively sorts them,
# and merges the sorted halves back together.
# -------------------------------------------------------------
def merge_sort(records, key):
    """
    Sorts customer records using Merge Sort.
    Does NOT use Python's built-in sorted() or .sort().
    Returns a new sorted list (non-destructive).
    """
    # Base case: a list with 0 or 1 item is already sorted
    if len(records) <= 1:
        return list(records)

    # Divide: split list into two halves
    mid = len(records) // 2
    left_half = merge_sort(records[:mid], key)
    right_half = merge_sort(records[mid:], key)

    # Conquer: merge the two sorted halves
    return _merge(left_half, right_half, key)


def _merge(left, right, key):
    """
    Merges two sorted lists into a single sorted list.
    """
    merged = []
    i = 0  # Pointer for left list
    j = 0  # Pointer for right list

    # Compare items from left and right halves
    while i < len(left) and j < len(right):
        val_left = get_sort_value(left[i], key)
        val_right = get_sort_value(right[j], key)

        if val_left <= val_right:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1

    # Append remaining items from left half
    while i < len(left):
        merged.append(left[i])
        i += 1

    # Append remaining items from right half
    while j < len(right):
        merged.append(right[j])
        j += 1

    return merged


# -------------------------------------------------------------
# 2. QUICK SORT
# Picks a pivot element, partitions items into smaller, equal,
# and larger sublists, and recursively sorts the sublists.
# -------------------------------------------------------------
def quick_sort(records, key):
    """
    Sorts customer records using Quick Sort.
    Does NOT use Python's built-in sorted() or .sort().
    Returns a new sorted list (non-destructive).
    """
    # Base case: a list with 0 or 1 item is already sorted
    if len(records) <= 1:
        return list(records)

    # Pick middle element as pivot
    pivot = records[len(records) // 2]
    pivot_val = get_sort_value(pivot, key)

    less = []
    equal = []
    greater = []

    # Partition records into three buckets
    for item in records:
        item_val = get_sort_value(item, key)
        if item_val < pivot_val:
            less.append(item)
        elif item_val > pivot_val:
            greater.append(item)
        else:
            equal.append(item)

    # Recursively sort smaller and larger parts, then combine
    return quick_sort(less, key) + equal + quick_sort(greater, key)
