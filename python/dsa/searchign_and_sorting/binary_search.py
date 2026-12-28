# let me implement the binary search in pythogn


## so lets say u have an array and u have to seach , so namrall every element u got to search one by one , but here u got to seach haldf of the array by given trager is bewllo the number of after the number ot the target they given right ,


def binary_seach(array, target):
    star = 0
    end = len(array) - 1
    while star <= end:
        mid = star + (end - star) // 2
        if array[mid] == target:
            return mid
        elif array[mid] > target:
            end = mid - 1
        else:
            star = mid + 1
    return mid


array = [
    2,
    4,
    5,
    5,
    6,
    7,
]
target = 5

print(binary_seach(array, target))


# so when  u need to sort , like when u get it if not sorted , u can use this to sort :
array.sort()
