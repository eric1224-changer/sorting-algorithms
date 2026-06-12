import math
import random
import time


def insertion_sort_count(arr):
    """Insertion sort. Returns the number of value comparisons made."""
    comparisons = 0
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while True:
            if j < 0:                  # ran off the front of the list
                break
            comparisons += 1           # one value comparison: arr[j] vs key
            if arr[j] <= key:          # found key's spot
                break
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return comparisons


def merge_count(left, right):
    """Like merge, but returns (merged_list, comparisons_made_here)."""
    result = []
    comparisons = 0
    i = j = 0
    while i < len(left) and j < len(right):
        comparisons += 1               # one value comparison: left[i] vs right[j]
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result, comparisons


def merge_sort_count(arr):
    """Returns (sorted_list, total_comparisons across all the merges)."""
    if len(arr) <= 1:
        return arr, 0
    mid = len(arr) // 2
    left, left_c = merge_sort_count(arr[:mid])
    right, right_c = merge_sort_count(arr[mid:])
    merged, merge_c = merge_count(left, right)
    return merged, left_c + right_c + merge_c


def worst_case_list(n):
    # A reverse-sorted list — insertion sort's worst case.
    return list(range(n, 0, -1))


def make_random_list(n):
    return random.sample(range(n * 10), n)


# --- Way 1: count comparisons on growing worst-case inputs ---
print(f"{'n':>6} {'insertion':>12} {'merge':>10} {'n^2':>14} {'n*log2(n)':>12}")
for n in [10, 100, 1000]:
    ins = insertion_sort_count(worst_case_list(n))
    _, mer = merge_sort_count(worst_case_list(n))
    print(f"{n:>6} {ins:>12} {mer:>10} {n * n:>14} {round(n * math.log2(n)):>12}")

print()

# --- Way 2: time both sorts with timestamps on a random input ---
n = int(input("How many numbers should I sort? "))
data = make_random_list(n)
ins_data = list(data)        # a copy, so both sorts get the same input
mer_data = list(data)

start = time.perf_counter()              # timestamp before
ins_comparisons = insertion_sort_count(ins_data)
ins_seconds = time.perf_counter() - start   # now minus then = elapsed

start = time.perf_counter()
_, mer_comparisons = merge_sort_count(mer_data)
mer_seconds = time.perf_counter() - start

print(f"n = {n}")
print(f"insertion sort: {ins_comparisons:>14} comparisons   {ins_seconds:.6f} s")
print(f"merge sort:     {mer_comparisons:>14} comparisons   {mer_seconds:.6f} s")