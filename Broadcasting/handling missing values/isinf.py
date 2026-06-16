#np.isinf( array )  a big number 10^1000
# return 1/0 true and false
#there are to type of isinf 1. posinf , 2.neginf

import numpy as np

arr=np.array([1 ,2,np.inf , 4 ,  -np.inf ,6])
print(np.isinf(arr))

replace_arr=np.nan_to_num(arr , posinf=100 , neginf=-1000)
print(replace_arr)