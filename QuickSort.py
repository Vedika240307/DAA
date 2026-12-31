arr = [10, 7, 8, 9, 1, 5]
stack = [(0, len(arr) - 1)]
while stack:
    low, high = stack.pop()
    if low < high:
        pivot = arr[high]
        i = low - 1
        for j in range(low, high):
            if arr[j] <= pivot:
                i += 1
                arr[i], arr[j] = arr[j], arr[i]
        pivot_index = i + 1
        arr[pivot_index], arr[high] = arr[high], arr[pivot_index]
        if pivot_index - 1 > low:
            stack.append((low, pivot_index - 1))
        if pivot_index + 1 < high:
            stack.append((pivot_index + 1, high))
print("Sorted array:", arr)
