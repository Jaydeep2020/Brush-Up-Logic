# Q – Find 2nd Maximum number from a List.

def Second_Largest(nums):
  max_val = float('-inf')
  sec_max = float('-inf')

  for num in nums:
    if max_val < num:
      sec_max = max_val
      max_val = sec_max
    elif sec_max < num and num != max_val:
      sec_max = num

  return sec_max

nums = [12,10,4,15,20,2,14]
sec_max = Second_Largest(nums)
print(sec_max)
