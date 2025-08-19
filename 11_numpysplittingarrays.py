# Splitting arrays in numpy - it is reverse to joining, breaking thearray
# array_split()

# Split the array in 3 parts:
import numpy as np 
durgesh = np.array([1,2,3,4,5,6])
durgeshnew = np.array_split(durgesh, 3)
print(durgeshnew)   # Output:[array([1, 2]), array([3, 4]), array([5, 6])]

# Now we will split this array in 4 parts
import numpy as np 
durgesh = np.array([1,2,3,4,5,6])
durgeshnew = np.array_split(durgesh, 4)
print(durgeshnew)    #Output:[array([1, 2]), array([3, 4]), array([5]), array([6])]

# Split into array with index
import numpy as np 
durgesh = np.array([1,2,3,4,5,6])
durgeshnew = np.array_split(durgesh, 3)
print(durgeshnew[0])      #Output:[1 2]
print(durgeshnew[1])      #Output:[3 4]
print(durgeshnew[2])      #Output:[5 6]