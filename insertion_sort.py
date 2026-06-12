def insertion_sort(arr):
    # Sort arr in place, smallest to largest.
    # Start at index 1. For each item, hold it in `key`, then slide
    # every larger item to its left one step right until you reach
    # the spot where `key` belongs, and drop it in.
    # implement your code here
    length = len(arr)
    for i in range(length):
        key = arr[i]
        j=i-1
        while j>=0 and key<arr[j]:
            arr[j+1] =arr[j]
            j-=1
        arr[j+1] =key
            




# Test your implementation
nums = [5, 2, 9, 1, 5, 6]
insertion_sort(nums)
print(nums)              # expected: [1, 2, 5, 5, 6, 9]

reverse = [4, 3, 2, 1]
insertion_sort(reverse)
print(reverse)           # expected: [1, 2, 3, 4]

empty = []
insertion_sort(empty)
print(empty)             # expected: []

single = [42]
insertion_sort(single)
print(single)            # expected: [42]

# Add a few cases of your own, with the expected result noted:
# - a list that's already sorted
sorted = [1,2,3,4,5,6,7,8,9]
insertion_sort(sorted)
print(sorted)
# - a list where every element is the same
same =[1,1,1,1,1,1,1,1,1]
insertion_sort(same)
print(same)
# - a list with negative numbers
negative =[-1,-4,90,77,-34]
insertion_sort(negative)
print(negative)