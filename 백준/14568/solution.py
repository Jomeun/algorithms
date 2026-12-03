n = int(input())

'''
택희 = x
영훈 = y
남규 = z
x+y+z = n
z >= y+2
z, y, z  != 0
x%2 != 1
'''

answer = 0
for x in range(1,100):
    if(x%2 == 1) :
        continue
    for y in range(1,100):
        for z in range(1,100):
            if (z < y+2):
                continue
            if(x+y+z == n):
                answer += 1

print(answer)

