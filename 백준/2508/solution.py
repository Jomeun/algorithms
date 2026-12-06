"""
n * m 행렬이 주어지면
n*m 으로 한번
m*n 으로 한번 
해서 그 합계 더해야겠다

"""
t = int(input())

for _ in range(t):
    input()
    r, c = map(int,input().split())
    arr = []
    for i in range(0,r):
        k = list(input())
        arr.append(k)


    cnt = 0

    for i in range(0, r):
        for j in range(0, c-2):
            if (arr[i][j] == '>' and arr[i][j+1] == 'o' and arr[i][j+2] == '<'):
                cnt+=1

    for j in range(0, c):
        for i in range(0, r-2):
            if (arr[i][j] == 'v' and arr[i+1][j] == 'o' and arr[i+2][j] == '^'):
                cnt+=1

    print(cnt)
