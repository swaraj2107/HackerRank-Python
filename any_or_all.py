_ = int(input())
elements = list(map(int, input().split()))

all_positive = all(x >= 0 for x in elements)
any_palindrome = any(str(x) == str(x)[::-1] for x in elements)

print(all_positive and any_palindrome)
