n, m, k = map(int, input().split())
answer = 0

'''
k 에 들어가는 n, m 수에 따라 팀 수가 결정
인턴참여: kn, km
팀참여: tn,tm
'''

for kn in range(0, k+1):
    km = k-kn

    if(km > m):
        continue

    tn = n-kn
    tm = m-km

    t = min(tn//2, tm)

    answer = max(t, answer)



print(answer)
