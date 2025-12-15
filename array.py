# find largest element in array

arr = [23, 20, 2, 646, 532, 466, 36, 673, 8790, 9430, 21000, 2]

def find_largest(a):
    largest = a[0]
    for i in a:
        if i > largest:
            largest = i
        
    return largest

# largest_elem = find_largest(arr) 
# print(f"largest element of an array is: {largest_elem}")


# find the samllest element in array

def find_smallest(a):
    smallest =  a[0]
    for i in a:
        if i < smallest :
            smallest = i
            # print(smallest)
    return smallest

# smallest_elem = find_smallest(arr)
# print(f"Smallest element of array is: {smallest_elem}")


# reverse an array without using reverse()


    





