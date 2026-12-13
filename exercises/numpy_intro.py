import numpy as np

# a=np.array([1,2,3,4.5])
# print(a,a.dtype,a.shape)
# print(a*2)



b = np.array([[1, 2, 3], [4, 5, 6]])
print(b.shape)
print(b.sum(axis=0))
print(b.sum(axis=1))