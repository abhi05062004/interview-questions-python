
list=[0,0,1,2,0,3,0,4,5]
for i in list:
    if i==0:
        list.remove(i)
        list.append(i)
print(list)
#maintain order of 

nums = [0, 1, 2, 0, 3, 0, 4, 5]
nums.sort(reverse=True)
print(nums)
# Output: [5, 4, 3, 2, 1, 0, 0, 0]
# The above code does not maintain the relative order of non-zero elements.

######
# Two-pointer approach to maintain the relative order of non-zero elements
nums = [0, 1, 2, 0, 3, 0, 4, 5]

left = 0
right = len(nums) - 1

while left < right:
    if nums[left] == 0:
        # swap zero with element at right
        nums[left], nums[right] = nums[right], nums[left]
        right -= 1
    else:
        left += 1

print(nums)
########################
nums = [0, 1, 2, 0, 3, 0, 4, 5]

# Pointer to place the next non-zero element
pos = 0

# Move all non-zero elements to the front in order


#########################################
for num in nums:
    if num != 0:
        nums[pos] = num
        pos += 1

# Fill the rest of the list with zeros
while pos < len(nums):
    nums[pos] = 0
    pos += 1

print(nums)
# Output: [1, 2, 3, 4, 5, 0, 0, 0]
