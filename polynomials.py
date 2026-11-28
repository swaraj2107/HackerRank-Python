import numpy

a = numpy.array(input().split(), dtype=float)
b = float(input())

print(numpy.polyval(a, b))
