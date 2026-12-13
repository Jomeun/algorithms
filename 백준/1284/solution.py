while True:
    n_str = input()
    if n_str == '0':
        break

    width = 0
    for n in n_str:
        if(n == '1'):
            width += 2
        elif(n == '0'):
            width += 4
        else:
            width += 3

    width += len(n_str) + 1
    print(width)
"""
1 -> 2cm
0 -> 4cm
나머지 -> 3cm
여백 좌우 1cm
"""
