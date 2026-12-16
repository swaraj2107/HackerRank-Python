import re

def check_float(s):
    pattern = r'^[+-]?(\d+\.\d*|\.\d+)$'
    
    if re.match(pattern, s):
        try:
            float(s)
            return True
        except ValueError:
            return False
    else:
        return False

if __name__ == '__main__':
    import sys
    
    try:
        input_data = sys.stdin.read().split()
    except Exception:
        sys.exit(0)
        
    if not input_data:
        sys.exit(0)
        
    num_test_cases = int(input_data[0])
    test_cases = input_data[1:]
    
    test_cases = test_cases[:num_test_cases]
    
    for s in test_cases:
        if check_float(s):
            print("True")
        else:
            print("False")
