import sys
import numpy

data = sys.stdin.read().split()

n, m, p = int(data[0]), int(data[1]), int(data[2])

values = numpy.array(data[3:], dtype=int)
a = values[:n*p].reshape(n, p)
b = values[n*p:].reshape(m, p)

print(numpy.concatenate((a, b), axis = 0))
