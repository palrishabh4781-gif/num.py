# np.nan == np.nan function ko directly compare nhi kr skte h
# nan  Not a number

import numpy as np

arr=np.array([1 ,2,np.nan , 4 ,  np.nan ,6])
print(np.isnan(arr))