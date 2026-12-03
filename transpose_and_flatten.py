import sys
import numpy

data = sys.stdin.read().split()

n, m = int(data[0]), int(data[1])

values = numpy.array(data[2:], dtype=int).reshape(n, m)

print(values.transpose())
print(values.flatten())
