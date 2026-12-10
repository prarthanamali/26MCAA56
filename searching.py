# ================================================================
# PROJECT: SEVA KENDRA BANK
# MODULE: CUSTOMER SEARCHING ALGORITHMS
# Algorithms:
# 1. Linear Search
# 2. Binary Search
# ================================================================

from sorting import merge_sort


# -------------------------------------------------------------
# 1. LINEAR SEARCH
# Searches through customer records one-by-one from beginning to end.
# Works on both unsorted and sorted lists.
# Returns: (matches_list, comparisons_count)
# -------------------------------------------------------------
def linear_search(records, query):
    """
    Searches for customer records by Account Number or Name
    using the Linear Search technique.
    """
    if not records or not query:
        return [], 0

    query_str = str(query).strip().lower()
    matches = []
    comparisons = 0
    is_acc_number = query_str.isdigit()

    for customer in records:
        comparisons += 1
        acc = str(customer.get('account_number', '')).strip().lower()
        name = str(customer.get('name', '')).strip().lower()

        if is_acc_number:
            # Exact account number match
            if acc == query_str:
                matches.append(customer)
                break  # Account numbers are unique
        else:
            # Name match (contains query)
            if query_str in name:
                matches.append(customer)
                break

    return matches, comparisons


# -------------------------------------------------------------
# 2. BINARY SEARCH
# Divide-and-conquer search technique.
# Binary Search requires sorted records.
# Sorts records using Merge Sort before searching.
# Returns: (matches_list, comparisons_count)
# -------------------------------------------------------------
def binary_search(records, query):
    """
    Searches for customer records by Account Number or Name
    using the Binary Search technique.
    Records are arranged in sorted order first.
    """
    if not records or not query:
        return [], 0

    query_str = str(query).strip().lower()
    comparisons = 0
    is_acc_number = query_str.isdigit()

    # Binary Search requires sorted data: sort using Merge Sort
    search_field = 'account_number' if is_acc_number else 'name'
    sorted_records = merge_sort(list(records), search_field)

    low = 0
    high = len(sorted_records) - 1
    found_customer = None

    while low <= high:
        mid = (low + high) // 2
        comparisons += 1
        mid_record = sorted_records[mid]

        if is_acc_number:
            try:
                mid_val = int(mid_record.get('account_number', 0))
                target_val = int(query_str)
            except (ValueError, TypeError):
                mid_val = str(mid_record.get('account_number', '')).strip().lower()
                target_val = query_str

            if mid_val == target_val:
                found_customer = mid_record
                break
            elif target_val < mid_val:
                high = mid - 1
            else:
                low = mid + 1
        else:
            mid_name = str(mid_record.get('name', '')).strip().lower()

            if mid_name == query_str or query_str in mid_name:
                found_customer = mid_record
                break
            elif query_str < mid_name:
                high = mid - 1
            else:
                low = mid + 1

    matches = [found_customer] if found_customer else []
    return matches, comparisons
