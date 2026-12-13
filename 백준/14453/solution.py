n = int(input())
arr = [input() for _ in range(n)]

right = {}
left = {}
for i in range(0, n):
    x = arr[i]
    right[x] = right.get(x, 0) + 1

max_win = max(right.values())

for i in range(0, n):
    c = arr[i]

    left[c] = left.get(c, 0) + 1
    right[c] = right.get(c, 0) - 1

    win_cnt = max(left.values()) + max(right.values())

    max_win = max(max_win, win_cnt)


print(max_win)


