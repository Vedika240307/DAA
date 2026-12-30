arr = [64, 25, 12, 22, 11]
n = len(arr)
size = 1
while size < n:
    for start in range(0, n, size * 2):
        mid = min(start + size, n)
        end = min(start + size * 2, n)
        left = arr[start:mid]
        right = arr[mid:end]
        i = j = 0
        k = start
        while i < len(left) and j < len(right):
            if left[i] < right[j]:
                arr[k] = left[i]
                i += 1
            else:
                arr[k] = right[j]
                j += 1
            k += 1
        while i < len(left):
            arr[k] = left[i]
            i += 1
            k += 1
        while j < len(right):
            arr[k] = right[j]
            j += 1
            k += 1
    size *= 2
print(arr)
