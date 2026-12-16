s = input()

"""
s개수 누적합 배열
k개수 누적합 배열
s * 2 = k 인 구간 찾아서 리턴
"""
prefix_s = [0]
prefix_k = [0]
for i in range(0, len(s)):
    prefix_s.append(prefix_s[i] + 0)
    prefix_k.append(prefix_k[i] + 0)

    if(s[i] =='S'):
        prefix_s[i+1] = prefix_s[i] + 1
    elif(s[i] =='K'):
        prefix_k[i+1] = prefix_k[i] + 1


answer = -1
first = {0: 0}
for i in range(1, len(s)+1):
    x = 2 * prefix_s[i] - prefix_k[i]

    if x not in first:
        first[x] = i
    else:
        l = first[x]

        if prefix_s[i] - prefix_s[l] > 0:
            answer = max(answer, i-l)



print(answer)
