def quick_sort(arr):

    if len(arr) <= 1:
        return arr
    pivot = arr[0]

    left = []
    right = []

    for i in arr[1:]:

        if i <= pivot:
            left.append(i)
        else:
            right.append(i)

    # Recursively sort both parts
    return quick_sort(left) + [pivot] + quick_sort(right)


arr = [45, 20, 80, 10, 60, 30, 90]

print("Original Array:", arr)

result = quick_sort(arr)

print("Sorted Array:", result)
