heights = []
for x in range(1,10):
    h = int(input())
    heights.append(h)

total = 0
for x in heights:
    total += x

fake = []
for i in range(0,9):
    sum = total
    sum -= heights[i]
    is_end = False
    for j in range(i+1,9):
        if(sum - heights[j] == 100):
            fake.append(i)
            fake.append(j)
            is_end = True
            break;
    if(is_end):
        break;

answers = []
for h in range(0,9):
    if h in fake:
        continue
    answers.append(heights[h])

answers.sort()

for x in answers:
    print(x)
        
