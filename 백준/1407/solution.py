a, b = map(int, input().split())

total = 0
k = 1
while k <= b:
    cnt = b // k - (a-1) // k
    next = b // (2*k) - (a-1) // (2*k)

    total += (cnt - next) * k
    k *= 2

print(total)
