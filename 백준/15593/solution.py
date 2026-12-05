n = int(input())

cows = []
for _ in range(n):
    s, e = map(int, input().split())
    cows.append([s, e])


answer = 0
for i in range(0, n):
    times = [0] * 1001
    for j in range(0, n):
        if(i == j):
            continue
        for t in range(cows[j][0], cows[j][1]):
            if(times[t] != 1):
                times[t] = 1
    answer = max(answer, sum(times))



print(answer)
    
    
