def merge(left, right):
    # Both `left` and `right` are already sorted.
    # Walk a finger down each list, repeatedly taking the smaller
    # of the two front items, until one list runs out. Then tack on
    # whatever remains in the other. Return the combined sorted list.
    # implement your code here
    result = []
    i =j =0
    while i <len(left) and j<len(right):
        if left[i]<=right[j]:
            result.append(left[i])
            i+=1
        else:
            result.append(right[j])
            j+=1
    result.extend(left[i:])
    result.extend(right[j:])
    return result


def merge_sort(arr):
    # Base case: a list of 0 or 1 items is already sorted — return it.
    # Otherwise split arr into two halves, merge_sort each half,
    # and merge the two sorted halves back together.
    # implement your code here
    if len(arr)<=1:
        return arr
    mid = len(arr)//2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return merge(left,right)


# Test merge on already-sorted halves
print(merge([1, 3, 5], [2, 4, 6]))   # expected: [1, 2, 3, 4, 5, 6]
print(merge([], [1, 2]))             # expected: [1, 2]

# Test the full sort
print(merge_sort([3, 1, 4, 1, 5, 9, 2, 6]))  # expected: [1, 1, 2, 3, 4, 5, 6, 9]
print(merge_sort([5]))                        # expected: [5]
print(merge_sort([]))                         # expected: []
print(merge_sort([9, 8, 7, 6, 5]))            # expected: [5, 6, 7, 8, 9]

# Add a few cases of your own, with the expected result noted:
# - an odd-length list, so the split halves aren't equal
print(merge_sort([7, 2, 5, 1, 8]))
# - a list with negative numbers
print(merge_sort([-67, 4, -1, 34, -70]))
# - a list with several repeated values
print(merge_sort([1, 1, 1, 3, 1, 3]))