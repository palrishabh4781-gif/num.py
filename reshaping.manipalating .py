# Reshaping = dimension(shape) without modify    arr.reshape()
# reshape (row ,columns) specify new shape if dimension match

import numpy as np

arr=np.array([11,20,30,40,50,60])
reshaped_Arr=arr.reshape(2, 3)
print(reshaped_Arr)