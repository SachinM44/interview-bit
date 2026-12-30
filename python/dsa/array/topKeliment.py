# Problem: return the k most frequent numbers. [1,1,1,2,2,3], k=2 → [1,2]. Follow-up: do better than O(n log n).

# so its so its so easy to udnertand the qn , so u geed to get the top frequest element from the array with the given limit wich is k


def getTopKfrequentElement(nums, k):
    ##first sotre that array in dict to get the count
    count = {}
    for n in nums:
        if n in count:
            count[n] = count[n] + 1
        else:
            count[n] = 1

    # next order the that dict as high numer comes first and u can slice those number
    sort = sorted(count, key=count.get, reverse=True)
    return sort[:k]


nums = [3, 3, 4, 5, 6, 6, 6, 1, 1, 1]
k = 2

print(getTopKfrequentElement(nums, k))
