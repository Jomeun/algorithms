from math import gcd

m = int(input())

arr = []
for _ in range(m):
    arr.append(list(map(int, input().split())))


for nums in arr:
    gcds = []
    for i in range(0, len(nums)):
        for j in range(i+1, len(nums)):
            gcds.append(gcd(nums[i], nums[j]))
    gcds.sort(reverse=True)
    print(gcds[0])
