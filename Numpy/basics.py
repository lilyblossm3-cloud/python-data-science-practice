def calculate(mylist):
    if not mylist:
        return None
    minimum = mylist[0]
    maximum = mylist[0]
    total = 0
    for i in range(len(mylist)):
        if mylist[i] > maximum:
            maximum = mylist[i]
        if mylist[i] < minimum:
            minimum = mylist[i]
        total = total + mylist[i]
    average = total / len(mylist)
    return {'min': minimum, 'max': maximum, 'avg': average}

print(calculate([1, 2, 3, 4, 5]))
print(calculate([10, 3, 7, 1, 9]))
print(calculate([]))