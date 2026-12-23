arr = [10, 25, 30, 45, 50]
target = int(input("Enter the number to search: "))

found = -1

for i in range(len(arr)):
    if arr[i] == target:
        found = i
        break

if found != -1:
    print("Element found at index:", found)
else:
    print("Element not found")
