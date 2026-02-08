def move_zero(nums):
    pos = 0
    for i in range(len(nums)):
        if nums[i] != 0:
            nums[i],nums[pos] = nums[pos],nums[i]
            pos = pos + 1
    return nums
            
    

nums = [0,1,0,3,12]
print(move_zero(nums))