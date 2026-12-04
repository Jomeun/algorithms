a, b, c, d, e = map(int, input().split())

'''
100 * 100 * 100 까지 다 탐색 돌려야겠다
'''
answer = 0
for x in range(1, 1000000):
    cnt = 0
    if x%a == 0:
        cnt+=1
    if x%b == 0:
        cnt+=1
    if x%c == 0:
        cnt+=1
    if x%d == 0:
        cnt+=1
    if x%e == 0:
        cnt+=1
    if cnt >= 3:
        answer = x
        break;

print(answer)
