import math

arr = []
for _ in range(4):
    x, y = map(int, input().split())
    arr.append([x,y])

answers = []
"""
유미 고정하고
나머지 사람 순서 경우의 수 다 구해서
가장 작은수 구하면 되는거 아닌가?
123
132
213
231
312
321

01
02
03

12
13
23
"""
humans = [[1,2,3],[1,3,2],[2,1,3],[2,3,1],[3,1,2],[3,2,1]]

for h1, h2, h3 in humans:
    d1 = (arr[0][0]-arr[h1][0])**2 + (arr[0][1]-arr[h1][1])**2
    d2 = (arr[h1][0]-arr[h2][0])**2 + (arr[h1][1]-arr[h2][1])**2
    d3 = (arr[h2][0]-arr[h3][0])**2 + (arr[h2][1]-arr[h3][1])**2

    answers.append(math.sqrt(d1)+math.sqrt(d2)+math.sqrt(d3))


answers.sort()
print(int(answers[0]))
