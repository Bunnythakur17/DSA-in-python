lst = []
def printReverse(N):
    print(N)
    lst.append(N)
    if N > 0 :
        printReverse(N-1)
        
printReverse(10)
print(lst)