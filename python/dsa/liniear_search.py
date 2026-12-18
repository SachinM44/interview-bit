def liniear_seach(array, target):
    for i in range(len(array)):
        if array[i] == target:
            return i
    return -1


print(liniear_seach([1, 23, 43, 4, 4, 3], 4))

# so here the time complexity here i o (n ) becouse
