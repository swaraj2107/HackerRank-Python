import re

def solve(s):
    for i in range(len(s) - 1):
        if s[i].isalnum():
            if s[i] == s[i+1]:
                return s[i]
    
    return -1

if __name__ == '__main__':
    s = input()
    print(solve(s))
