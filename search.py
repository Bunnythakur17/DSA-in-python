import numpy as np

list = [2, 5, 7, 8, 10, 12, 3, 9]
arr = np.array(list)

for i in range(len(arr)):
    for j in range(i + 1, len(arr)):
        s = arr[i] + arr[j]
        if 9 <= s <= 15:
            print(f"{arr[i]} + {arr[j]} = {s}")



# --------- binary search -------------- #

def binary_search(arr, target):
    low = 0
    high = len(arr) - 1

    while low <= high:
        mid = (low + high) // 2

        if arr[mid] == target:
            return mid  # Element found
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1

    return -1  # Element not found


arr = [7, 22, 101, 210, 231, 299, 314, 487, 600]
target = 299


result = binary_search(arr, target)

if result != -1:
    print(f"Element found at index {result}")
else:
    print("Element not found")
















