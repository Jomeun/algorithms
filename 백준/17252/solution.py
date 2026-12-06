n = int(input())

x = 1
while n > 3**x:
    x+=1

cnt = 0
for i in range(x, -1, -1):
    k = n - 3**i
    if(k >= 0):
        n -= 3**i
        cnt+=1
    # elif(k < 0):
    #     continue
    # elif(k == 0):
    #     n -= 3**i
    #     cnt+=1
    #     break

if (n == 0 and cnt >= 1):
    print('YES')
else:
    print('NO')
