a, b, c, d, e, f = map(int, input().split())

answer_x = 0
answer_y = 0
for x in range(-999, 1000):
    for y in range(-999, 1000):
        if(a*x + b*y == c and d*x + e*y == f):
            answer_x = x
            answer_y = y
            break;

print(answer_x, answer_y)
