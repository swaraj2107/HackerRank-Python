import sys
import numpy

data = sys.stdin.read().split()
n = int(data[0])

a = numpy.array(data[1:], dtype=float).reshape(n, n)

print(round(numpy.linalg.det(a),2))
