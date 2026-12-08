N = int(input())

for _ in range(N):
    a_N = int(input())
    a = set(map(int, input().split()))
    b_N = int(input())
    b = set(map(int, input().split()))
    
    print(a.issubset(b))
