"""
np.delete(array , index ,axis=none)
axis none kya krta h==flatten array(1d ) me se delete krna h 

"""
import numpy as np

arr=np.array([10,20, 30, 40, 50 ,60, 70 ,80, 90])
new_arr=np.delete(arr , 4)
print(new_arr)