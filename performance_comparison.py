import numpy as np
import time

size = 1000000

# Python list
py_list = list(range(size))
start = time.time()
[x * 2 for x in py_list]
print("Python list time:", time.time() - start)

# NumPy array
np_array = np.array(py_list)
start = time.time()
np_array * 2
print("NumPy array time:", time.time() - start)