# What is set? : a set is a collection of unique elements. 
# for creating the set we use numpy's unique() method to find the unique elements from any array:

# Here we will convert the array with repeated element to a set 
import numpy as np 
durgesh = np.array([1,1,1,2,3,4,5,5,6,7])
durgeshnew = np.unique(durgesh)
print(durgeshnew)     #Output: [1 2 3 4 5 6 7]

# To find the unique values of 2 1D array , we will use union() method.
import numpy as np 
durgesh1 = np.array([1,2,3,4])
durgesh2 = np.array([3,4,5,6])
durgeshnew = np.union1d(durgesh1, durgesh2)
print(durgeshnew)      #Output:  [1 2 3 4 5 6]

# To find the only values that are present in both array, we will use intersection() method.
import numpy as np 
durgesh1 = np.array([1,2,3,4])
durgesh2 = np.array([3,4,5,6])
durgeshnew = np.intersect1d(durgesh1, durgesh2, assume_unique=True)
print(durgeshnew)       #Output: [3 4]

# To find the only values that arein 1st set and NOT present in the 2nd set: use setdiff1d()
import numpy as np 
durgesh1 = np.array([1,2,3,4])
durgesh2 = np.array([3,4,5,6])
durgeshnew = np.setdiff1d(durgesh1, durgesh2, assume_unique=True)
print(durgeshnew)      #Output: [1 2]

# To find the only values that are NOT present in BOTH the sets. use setxor1d() 
import numpy as np 
durgesh1 = np.array([1,2,3,4])
durgesh2 = np.array([3,4,5,6])
durgeshnew = np.setxor1d(durgesh1, durgesh2, assume_unique=True)
print(durgeshnew)       #Output: [1 2 5 6]