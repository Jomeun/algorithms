n = int(input())

arr = []
for _ in range(n):
    k = int(input())
    arr.append(k)


"""
가장 큰거 표하나 뺌
1번 이랑비교
1번이 1등이될때까지 반복
"""

cnt = 0

n1 = arr[0]
sub_arr = arr[1:n]
max_sbu_arr = 0
if len(sub_arr) > 0:
    max_sbu_arr = max(sub_arr)

while n1 <= max_sbu_arr:
    sub_arr.sort()
    sub_arr[n-2] -= 1
    n1+=1
    cnt+=1
    max_sbu_arr = max(sub_arr)




print(cnt)
