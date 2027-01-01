# Take [10, 5, 12, 11]:

# 5 is alone, because there is no 4 or 6.
# 10, 11, 12 come one after another, so that's 3 numbers.


def longestConsecutive(nums):
    numbers = set(nums)  ## addding this to get teh max speed
    best = 0
    for n in numbers:
        if n - 1 not in numbers:
            current = n
            lenth = 1

            while current + 1 in numbers:
                current = current + 1
                lenth = lenth + 1
                if lenth > best:
                    best = lenth

    return best


nums = [100, 23, 444, 2, 3, 5, 4, 2]

print(longestConsecutive(nums))
