a, b, n, w = map(int, input().split())

answer = []
for x in range(1, 1001):
    if n-x <= 0:
        continue
    is_answer = a*x + b*(n-x) == w
    if(is_answer):
        answer.append(x)

if len(answer) == 1:
    print(answer[0], n-answer[0])
else:
    print(-1)
