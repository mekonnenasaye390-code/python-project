"""
import numpy as np
print(np.__version__)
my_list=[2,3,4,5]
print(my_list)
coo=my_list*2
print(coo)
coo=coo*3
print(coo)
array=np.array([2,3,4,5])
print(array)
print(type(array))
array=array*3
print(array)
""
import numpy as np

array= np.array([[1,2,3],
                 [4,2,5],
                 [2,4,7]])
print(array[0:3])
print(type(array[2]))
print(array + 1)
print(array - 1)
print(array*3)
"""
# true or false program
import numpy as np
doo= np.array([23,6,76,89,100,98,67,97])
print(doo>=60)
hoo=doo[doo>=50]
print(hoo)
print(np.random.uniform(low=20,high=50, size=60))
