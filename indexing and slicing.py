# # indexing
# import numpy as np

# arr=np.array([11,20,30,40,50])
# print(arr[0])
# print(arr[-3])

# #slicing   array[ start:stop:step]
# import numpy as np

# arr=np.array([10,20,30,40,50]) 
# print(arr[1:5])
# print(arr[::2])
# print(arr[::-1])

# print("\n----indexing & slicing---")
# print("frist element of arr1:",arr[0])
# print("last element of arr1:",arr[-1])
# print("frist 3 element:",arr[:3])
# print("last 2 element :",arr[-2:])




import numpy as np
# from scipy import stats

# 31. Find the mean, median, and standard deviation of an array of 100 random values
arr31 = np.random.rand(100)
mean31 = np.mean(arr31)
median31 = np.median(arr31)
std31 = np.std(arr31)
print("Mean:", mean31, "Median:", median31, "Std Dev:", std31)
