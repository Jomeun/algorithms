arr = [int(input()) for _ in range(10)]
answer = 0

'''
1개 선택, 2개 선택... 10개 선택
(100 - sum)의 절대값 비교
누적합
'''
arr_sum = [0]

for i in range(0,10):
    arr_sum.append(arr_sum[i]+arr[i])

answer = arr_sum[1]
d1 = 100-arr_sum[1]

if(d1 < 0):
    d1 *= -1

for x in arr_sum:
    d2 = 100-x

    if(d2<0):
        d2 *= -1

    if(d1>d2):
        d1 = d2
        answer = x
    elif(d1==d2):
        if(answer < x):
            d1 = d2
            answer = x





print(answer)
