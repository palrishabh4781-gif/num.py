# .ravel() = it returns a view
# .flatten() = it returs a copy view

import numpy as np

arr_2d=np.array([[11,20,30],[40,40,50]])
print(arr_2d.ravel())
print(arr_2d.flatten())