def merge_sort(arr):

    if len(arr) <= 1:
        return arr

    # Divide array into two parts
    mid = len(arr) // 2

    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    return merge(left, right)
def merge(left, right):

    result = []

    while left and right:

        if left[0] < right[0]:
            result.append(left.pop(0))
        else:
            result.append(right.pop(0))

    result.extend(left)
    result.extend(right)

    return result

arr = [45, 12, 89, 33, 10, 67, 25]

print("Original Array:", arr)

sorted_array = merge_sort(arr)

print("Sorted Array:", sorted_array)
