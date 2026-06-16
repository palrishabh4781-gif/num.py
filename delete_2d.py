"""
np.delete(array , index ,axis=none)
axis none kya krta h==flatten array(1d ) me se delete krna h 

"""
import numpy as np

arr_2d=np.array([[10,20],[ 60, 70]])
new_arr_2d=np.delete(arr_2d , 1 , axis= 0)
print(new_arr_2d)