# Iterating Array - means going through the elements one by one or step by step. Like for loop

# Iterate the element of 1-D 
import numpy as np 
durgesh = np.array([1,2,3])
for  i in durgesh:
    print(i)   # Output:  1  2  3 

# Iterate 2-D
import numpy as np 
durgesh = np.array([[1,2,3], [4,5,6]])
for i in durgesh:
    print(i)   # Output: [1 2 3]
                         #[4 5 6]

# Iterate on each scalar element of the 2-D 
import numpy as np 
durgesh = np.array([[1,2,3], [4,5,6]])
for i in durgesh:
    for a in i:
        print(a)  # Output: 1 2 3 4 5 6

# Iterate 3-D
import numpy as np 
durgesh = np.array([[[1, 2,3],[4,5,6],[7,8,9],[10,11,12]]])
for i in durgesh :
    for a in i:
        for b in a:
            print(b)   #Output:1 2 3 4  5 6 7 8 9 10 11 12

# Iterating arrays using the nditer() function.
# Now we will Iterate on each scalar element
import numpy as np
durgesh = np.array([[[1,2,3], [4,5,6],[7,8,9]]])
for i in np.nditer(durgesh):
    print(i)   # Output: 1 2 3 4 5 6 7 8 9

# Now we will Iterate  with different step sizes
import numpy as np 
durgesh = np.array([[1,2,3,4], [5,6,7,8]])
for i in np.nditer(durgesh[:,  ::2]):
    print(i)   # Output:1 3 5 7