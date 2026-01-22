N, K, X = map(int, input().split())
A = list(map(int, input().split()))
A.sort(reverse=True)

total = 0
minTimes = N - K
for v in A[N - K:]:
    total += v
    minTimes += 1
    if total >= X:
        ans = minTimes
        break
else:
    ans = -1
    
print(ans)