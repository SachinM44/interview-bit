# Key idea: put each number in a set. If it's already there, you've found a duplicate.


def findDuplicate(nums):
    seen = set()

    for n in nums:
        if n in seen:
            return True
        seen.add(n)


nums = [2, 3, 4, 5, 3, 2, 4, 5, 4]
print(findDuplicate(nums))
