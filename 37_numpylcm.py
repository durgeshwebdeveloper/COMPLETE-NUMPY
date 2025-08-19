# Finding LCM ( Lowest Common Multiple)
# Here we will find the LCM of the 2 numbers.

import numpy as np 
durgesh1 = 4 
durgesh2 = 6 
durgeshnew = np.lcm(durgesh1, durgesh2)
print(durgeshnew)   #Output:   12
# => The answer of the above is 12 because the LCM of both numbers (4*3 = 12 and 6*2 = 12)

# Finding the LCM in an array: 
import numpy as np 
durgesh = np.array([3,6,9])
durgeshnew = np.lcm.reduce(durgesh)
# The reduce() method will use the ufunc, in this case the lcm() function on each element and it will reduce the array by 1 dimension.
print(durgeshnew)   #Output:   18

# Here we will find the LCM of all of an array where the array contains all integers from 1 to 10.
import numpy as np 
durgesh = np.arange(1, 11)
durgeshnew = np.lcm.reduce(durgesh)
print(durgeshnew)    #Output: 2520