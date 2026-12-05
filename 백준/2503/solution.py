n = int(input())

arr = []
for _ in range(n):
    num, s, b = map(int, input().split())
    arr.append([num, s, b])

cnt = 0
for x in range(100,1000):
    x_str = str(x)
    
    if '0' in x_str:
        continue

    if len(set(x_str)) != 3:
        continue
        
    for y in arr:
        y_str = str(y[0])
        s=0
        b=0
        for i in range(0,3):
            for j in range(0,3):
                if(x_str[i] == y_str[j]):
                    if(i==j):
                        s+=1
                    else:
                        b+=1
        if s != y[1] or b != y[2]:
            break
    else:
        cnt+=1


print(cnt)
