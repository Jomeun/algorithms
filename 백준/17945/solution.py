a, b = map(int, input().split())

answers = []

for x in range(-1000, 1001):
    isAnswer = x**2 + 2*a*x + b == 0
    if(isAnswer) :
        answers.append(x)

answers.sort()
print(*answers)
