arr = [-9, -4, 6, 5, 1, 2, 11, -4]

smallest = None

for i in arr:
    if i > 0:
        if smallest is None or i < smallest :
            smallest = i
            
print(smallest)