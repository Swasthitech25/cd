def remove_duplicates(nums):
    if not nums:
        return 0

    unique = [nums[0]]

    for i in range(1, len(nums)):
        if nums[i] != nums[i-1]:
            unique.append(nums[i])

    return len(unique)


print(remove_duplicates([1,1,2,2,3]))