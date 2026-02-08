def second_largest(nums):
    first = float('-inf')
    second = float('-inf')

    for num in nums:
        if num > first:
            second = first
            first = num
        elif num != first and num > second:
            second = num

    if second == float('-inf'):
        return -1
    return second

# nums=[8, 8, 7, 6, 5]
print(second_largest(nums=[8, 8, 7, 6, 5]))

