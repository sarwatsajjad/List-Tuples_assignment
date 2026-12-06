nums = [10, 20, 30, 40, 50]
first, *middle, last = nums
nums = [last] + middle + [first]
print(nums)
