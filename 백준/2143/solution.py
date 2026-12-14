t = int(input())
n = int(input())
a_arr = list(map(int, input().split()))

m = int(input())
b_arr = list(map(int, input().split()))


"""
a 누적합 구함
b 누적합 구함
"""

prefix_sum_a = [0]
prefix_sum_b = [0]
for i in range(0, n):
    prefix_sum_a.append(a_arr[i] + prefix_sum_a[i])
for i in range(0, m):
    prefix_sum_b.append(b_arr[i] + prefix_sum_b[i])

a_dict = {}
b_dict = {}

for i in range(1, n + 1):
    for j in range(i, n + 1):
        x = prefix_sum_a[j] - prefix_sum_a[i - 1]
        a_dict[x] = a_dict.get(x, 0) + 1    

for i in range(1, m + 1):
    for j in range(i, m + 1):
        x = prefix_sum_b[j] - prefix_sum_b[i - 1]
        b_dict[x] = b_dict.get(x, 0) + 1    


cnt = 0

for x in a_dict:
    k = t - x
    cnt += a_dict[x] * b_dict.get(k, 0)

print(cnt)
