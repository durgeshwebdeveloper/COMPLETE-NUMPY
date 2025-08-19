#Reshaping => means changing the shape of an array, like adding or removing the elements.
#reshaping from 1-D to 2-D
import numpy as np
durgesh = np.array([1,2,3,4,5,6,7,8,9,10,11,12])
durgesh1 = durgesh.reshape(4,3)
print(durgesh1)       #Ouput:[[ 1  2  3] [ 4  5  6] [ 7  8  9] [10 11 12]]
#  => 4 part banana hai teen teen ka 

# Reshaping from 1-D to 3-D
import numpy as np
durgesh = np.array([1,2,3,4,5,6,7,8,9,10,11,12])
durgesh1 = durgesh.reshape(2,3,2)
print(durgesh1)    #Ouput:[[[ 1  2]  [ 3  4]  [ 5  6]]  [[ 7  8]  [ 9 10]   [11 12]]]

# # Return copy or view
import numpy as np
durgesh = np.array([1,2,3,4,5,6,7,8])
print(durgesh.reshape(2,4).base)    #Ouput:[1 2 3 4 5 6 7 8]

# # Unknown Dimensions =>  You are only allowed to have one unknown dimension. pass-1.
import numpy as np
durgesh = np.array([1,2,3,4,5,6,7,8])
durgesh1 = durgesh.reshape(2,2,-1)
print(durgesh1)     #Ouput:[[[1 2]  [3 4]]  [[5 6]   [7 8]]]

# #Flattening the array by converting multidimensional array in 1-D.
import numpy as np
durgesh = np.array([[1,2,3],[4,5,6]])
durgesh1 = durgesh.reshape(-1)
print(durgesh1)     #Ouput:[1 2 3 4 5 6]

#There are lot of functions for changing the shapes of an array in numpy.Like flatten, ravel and also rearranging the element rot90,flip,fliplr,
# flipud. They all are actually comes under advanced numpy.
