n, k, a, b = map(int, input().split())

arr = [k] * n

"""
앞에서부터 K개씩 물주고 넘어가고 
0인거 찾으면 되는거아닌가?
"""
s = 0
day = 0
while 0 not in arr:
    # 범위 계산
    """
    a 가 n의 약수네 딱맞게 들어가겠네
    """
    r = []
    for i in range(s, s+a):
        r.append(i)

    # 물 계산
    for i in range(0, n):
        arr[i] -= 1
        if i in r:
            arr[i] += b


    # 날짜 계산
    day += 1

    # 시작점 계산
    if (s+a == n):
        s=0
    else:
        s+=a

print(day)
