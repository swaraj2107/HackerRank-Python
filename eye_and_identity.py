import numpy

numpy.set_printoptions(legacy='1.13')
dim_arr = tuple(map(int, input().split()))

print(numpy.eye(dim_arr[0], dim_arr[1]))
