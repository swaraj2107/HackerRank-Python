cube = lambda x: x**3

def fibonacci(n):
    if n <= 0:
        return []
    
    if n == 1:
        return [0]
    
    series = [0, 1]
    for i in range(2, n):
        next_val = series[-1] + series[-2]
        series.append(next_val)
        
    return series    

if __name__ == '__main__':
    n = int(input())
    print(list(map(cube, fibonacci(n))))
