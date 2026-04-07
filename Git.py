
    
# list1 = [5, 10, 15, 20, 25]

# list1 =[i for i in list1 if i>15 ]
# print(list1)


# import os


# try:
#     f = open("data.txt", "r")
#     print("found")
#     f.close()
        
# except FileNotFoundError :
#     print("File not found! ")


# lis = [4,5,2,7,9,1,5,2,7,5,1,3,8]

# hh = lis.unique(lis)

# print(hh[[0,1,2]])


# 1. Create a NumPy array from list [10, 20, 30, 40, 50]
# 👉 Print its shape and datatype

# import numpy as np
# arr = np.array([1,2,3,4,5])
# print(arr.shape,arr.dtype)

# ----------------------------------------------------------
# 2. Create an array of zeros with shape (3, 4)

# import numpy as np
# arr = np.zeros(([3,4]), dtype = int)
# print(arr)


# 3. Create an array of ones with shape (2, 5)

# import numpy as np 
# arr = np.ones([2,5])
# print(arr)

# 4. Create an array using np.arange() from 1 to 20

# import numpy as np
# arr = np.arange(1,20)
# print(arr)