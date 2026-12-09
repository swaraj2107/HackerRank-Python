a = set(map(int, input().split()))
a_N = len(a)

result_set = []
n = int(input())

for _ in range(n):
    temp = set(map(int, input().split()))
    if(temp.issubset(a) and a_N > len(temp)):
        result_set.append(True)
        
    else:
        result_set.append(False)
        
if False in result_set:
    print("False")
    
else:
    print("True")
