# Joining the numpy array - here for this we will pass concatenate()
import numpy as np 
durgesh = np.array([1,2,3])
durgesh1 = np.array([4,5,6])
durgesh2 = np.concatenate((durgesh, durgesh1))
print(durgesh2)   # Output:[1 2 3 4 5 6]

# Joining of 2-D arrays along with rows(axis = 1) 
import numpy as np 
durgesh = np.array([[1,2], [3,4]])
durgesh1 = np.array([[5, 6 ], [7, 8]])
durgesh2 = np.concatenate((durgesh, durgesh1), axis = 1)
print(durgesh2)    #Output:[[1 2 5 6]  [3 4 7 8]]

# Joining arrays using stack function
import numpy as n 
durgesh = np.array([1,2,3])
durgesh1 = np.array([4,5,6])
durgesh2 = np.stack((durgesh, durgesh1), axis = 1)
print(durgesh2)   #Output:[[1 4] [2 5] [3 6]]

# Stacking along with rows: hstack()
import numpy as np
durgesh = np.array([1,2,3])
durgesh1 = np.array([4,5,6])
durgesh2 = np.hstack([durgesh, durgesh1])
print(durgesh2)    #Output:[1 2 3 4 5 6]

# Stacking along with column
import numpy as np
durgesh = np.array([1,2,3])
durgesh1 = np.array([4,5,6])
durgesh2 = np.vstack([durgesh, durgesh1])
print(durgesh2)     #Output:[[1 2 3] [4 5 6]]


# Stacking along with height(depth) 
import numpy as np
durgesh = np.array([1,2,3])
durgesh1 = np.array([4,5,6])
durgesh2 = np.dstack([durgesh, durgesh1])
print(durgesh2)     #Output:[[[1 4]  [2 5]  [3 6]]]
