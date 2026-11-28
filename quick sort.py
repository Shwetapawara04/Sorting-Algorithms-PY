def quick_sort(arr):

    if len(arr) <= 1:
        return arr

    # Select pivot element
    pivot = arr[0]

    # Divide elements
    left = [x for x in arr[1:] if x <= pivot]
    right = [x for x in arr[1:] if x > pivot]

    # Recursively sort both parts
    return quick_sort(left) + [pivot] + quick_sort(right)

arr = [45, 20, 80, 10, 60, 30, 90]

print("Original Array:", arr)

result = quick_sort(arr)

print("Sorted Array:", result)
