# summations : difference : Addition is done between 2 arguments whereas summation happens over n elements.

# Adding the 2 array
import numpy as np 
durgesh1 = np.array([1,2,3])
durgesh2 = np.array([1,2,3])
durgeshnew = np.add(durgesh1 , durgesh2)
print(durgeshnew)  #Output:  [2 4 6]

# Sum the values in  2 array:
import numpy as np 
durgesh1 = np.array([1,2,3])
durgesh2 = np.array([1,2,3])
durgeshnew = np.sum([durgesh1 , durgesh2])
print(durgeshnew)   #Output: 12

# Summation over an axis: if you specify axis = 1, numpy will sum the number in each array.
import numpy as np 
import numpy as np 
durgesh1 = np.array([1,2,3])
durgesh2 = np.array([1,2,3])
durgeshnew = np.sum([durgesh1 , durgesh2], axis = 1)
print(durgeshnew)   #Output: [6 6]

# Cumulative sum : means partially adding the element in array 
# Example : [1,2,3,4] would be [1, 1+2, 1+2+3, 1+2+3+4] = [1,3, 6, 10]  represent by cumsum()
import numpy as np 
durgesh = np.array([1,2,3])
durgeshnew = np.cumsum(durgesh)
print(durgeshnew)                #Output: [1 3 6]
