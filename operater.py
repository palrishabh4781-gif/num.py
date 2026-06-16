import numpy as np
arr1=np.array([2,4,5])
arr2=np.array([7,8,9])
print("array is sum",arr1+arr2)
print("array is sub",arr1-arr2)
print("array is mult",arr1*arr2)
print("array is div",arr1/arr2)
print("array is modules:",arr1%arr2)
#comp operation
print("\n----comp functions-----")
print("a>b",arr1>arr2)
print("a<b",arr1<arr2)
print("a==b",arr1==arr2)
print("a!=b",arr1!=arr2)

#aggregate function
print("\n----Aggregate functions-----")
print("sun of arr1",np.sum(arr1))
print("mean of a",np.mean(arr1))
print("max of a",np.max(arr1))
print("min of a",np.min(arr1))
print("std of a",np.std(arr1))