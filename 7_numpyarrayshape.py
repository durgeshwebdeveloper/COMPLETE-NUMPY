# Shape of an array => the shape of an array is the number of elements in each dimensions.
# Now we will try to  get the shape of any array.
import numpy as np
durgesh = np.array([[1,2,3,4],[5,6,7,8]])
print(durgesh.shape)    #Ouput:(2, 4)
#(2,4) which means the array has 2 dimensions and it has 4 elements.

#Now we will create a 5-D array using ndim:
import numpy as np
durgesh = np.array([1,2,3,4], ndmin=5)
print(durgesh)    #Ouput:[[[[[1 2 3 4]]]]]
print("Shape of array is ", durgesh.shape)    #Ouput:Shape of array is  (1, 1, 1, 1, 4)

