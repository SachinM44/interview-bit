def towSum(target, numbers):
    seen = {}
    for i, n in enumerate(numbers):
        needed = target - n
        if needed in seen:
            return (seen[needed], i)

        seen[i] = n


target = 3
numbers = [2, 3, 4, 5, 1, 1, 3, 4]

print(towSum(target, numbers))
