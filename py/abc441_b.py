N, M = map(int, input().split())  
S = input().strip()               
T = input().strip()               
Q = int(input())                  
common = set(S) & set(T)

for _ in range(Q):
    w = input().strip()
    setW = set(w)

    if setW <= common:
        print("Unknown")
    elif setW <= set(S):
        print("Takahashi")
    elif setW <= set(T):
        print("Aoki")
    else:
        print("Unknown")



# for name in w:
#     if all(c in common for c in name):  
#         print("Aoki")
#     else:
#         print("Takahashi")
#     if all(c in S for c in name):
#         print("Takahashi")
#     elif all(c in T for c in name):
#         print("Aoki")
#     else:       
#         print("Unknown")
