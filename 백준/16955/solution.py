arr = []
for _ in range(10):
    arr.append(list(input()))

win = False

'''
1. 가로로 5개 되는거 찾음
2. 세로로 5개 되는거 찾음
3. 우측 아래 대각선으로 5개 되는거 찾음
4. 좌측 아래 대각선으로 5개 되는거 찾음
'''

# 가로
for i in range(0,10):
    if (win):
        break
    for j in range(0,6):
        sub = arr[i][j:j+5]
        if(sub.count('X') == 4 and sub.count('.') == 1):
            win = True
            break
    else:
        continue
    break

# 세로
for i in range(0,6):
    if (win):
        break
    for j in range(0,10):
        sub = [arr[i+k][j] for k in range(5)]
        if(sub.count('X') == 4 and sub.count('.') == 1):
            win = True
            break
    else:
        continue
    break

# 우대각
for i in range(0,6):
    if (win):
        break
    for j in range(0,6):
        sub = [arr[i+k][j+k] for k in range(5)]
        if(sub.count('X') == 4 and sub.count('.') == 1):
            win = True
            break
    else:
        continue
    break

# 좌대각
for i in range(9,3,-1):
    if (win):
        break
    for j in range(0,6):
        sub = [arr[i-k][j+k] for k in range(5)]
        if(sub.count('X') == 4 and sub.count('.') == 1):
            win = True
            break
    else:
        continue
    break




if(win):
    print(1)
else:
    print(0)

            
