N = int(input())
X = list(map(int, input().split()))

ans = float('inf')

for P in range(min(X), max(X) + 1):
    total = 0
    for x in X:
        total += (x - P) *(x - P)
    ans = min(ans, total)

print(ans)