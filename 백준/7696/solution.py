from itertools import permutations

nums = []
for i in range(1,11):
    for x in permutations("0123456789", i):
        if len(nums) >= 1000000:
            break
        if x[0] == '0':
            continue
        nums.append(int(''.join(x)))
    else:
        continue
    break

while True:
    n = int(input())

    if(n == 0):
        break;

    print(nums[n-1])
