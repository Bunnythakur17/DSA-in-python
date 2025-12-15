import numpy as np

arr = np.array([9, -3, 5, 2, 6, 8, -6, 1, 3])

# print(arr[len(arr)-1])
def partition(a, low, high):
    pivot = a[high]             # high == len(arr)-1, arr[8] == 3 == pivot 
    i = low - 1                 # low == 0, i == 0 - 1 == -1
    for j in range(low, high):     # j -> 0 to 8
        if a[j] <= pivot:
            i +=1              # if ture i == -1 -> 0, 
            a[i], a[j] =  a[j], a[i]  # swap  
    # print(a)
    # print(i)
    a[i+1], a[high] = a[high], a[i+1]
    # print(a)
    return i + 1


def quick_sort(a, low, high):
    if low < high:
        pi = partition(a, low, high)
        # print(pi)
                
        quick_sort(a, low, pi-1)
        quick_sort(a, pi+1, high)
    
print(arr)
quick_sort(arr, 0, len(arr)-1)
print(arr)


# print(len(arr))

# a = range(len(arr)-1)
# print(a)