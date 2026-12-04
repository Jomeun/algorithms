a, b, c, n = map(int, input().split())
available = False

'''
ax + by + cz = n
'''
for z in range(0, n//c+1):
    for y in range(0, n//b+1):
        for x in range(0, n//a+1):
            total = (c*z) + (b*y) + (a*x)
            if(total == n):
                available = True
                break;




if(available):
    print(1)
else:
    print(0)
