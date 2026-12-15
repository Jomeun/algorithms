n, k = map(int, input().split())

genres = [[] for _ in range(11)]

for _ in range(n):
    price, genre = map(int, input().split())
    genres[genre].append(price)

for i in range(1, 11):
    genres[i].sort(reverse=True)


prices = [[] for _ in range(11)]

for genre in range(1, 11):
    prices[genre].append(0)
    total = 0

    for j in range(1, len(genres[genre]) + 1):
        total += genres[genre][j - 1]
        bonus = j * (j - 1)

        prices[genre].append(total + bonus)

dp = [0] + [float('-inf')] * k

for genre in range(1, 11):

    new_dp = [float('-inf')] * (k + 1)

    for total in range(k + 1):
        for j in range(len(prices[genre])):

            if j > total:
                break

            price = dp[total - j] + prices[genre][j]

            new_dp[total] = max(new_dp[total], price)

    dp = new_dp

print(dp[k])
 

