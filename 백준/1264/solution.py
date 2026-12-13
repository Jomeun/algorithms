arr = []
while True:
    str = input()
    if str == '#' :
        break
    arr.append(str)

vowels = ['a','e','i','o','u', 'A' ,'E', "I", "O", "U"]
for s in arr:
    cnt = 0
    for c in s:
        if c in vowels:
            cnt += 1
    print(cnt)

