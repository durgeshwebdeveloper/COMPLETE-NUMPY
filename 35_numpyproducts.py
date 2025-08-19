# Products: use prod() function.
# Here we will find the product of the element of the below array.
import numpy as np 
durgesh = np.array([1,2,3,4])   #1*2*3*4   = 24 
durgeshnew = np.prod(durgesh)
print(durgeshnew)   #Output:  24

# Here we will find the product of elements in 2 different array: 
import numpy as np 
durgesh1 = np.array([1,2,3,4])
durgesh2 = np.array([5,6,7,8])
durgeshnew = np.prod([durgesh1, durgesh2])   #1*2*3*4*5**6*7*8 = 40320
print(durgeshnew)    #Output:  40320
 
# Product over an axis:
import numpy as np 
durgesh1 = np.array([1,2,3,4])
durgesh2 =  np.array([5,6,7,8])
durgeshnew = np.prod([durgesh1, durgesh2], axis= 1) 
print(durgeshnew)    #Output:  [  24 1680]

# Cumulative product: 
# Example the partial product of [1,2,3,4] is [1, 1*2, 1*2*3, 1*2*3*4]  = [ 1,2, 6, 24] represented by cumprod().
import numpy as np 
durgesh = np.array([5,6,7,8])
durgeshnew = np.cumprod(durgesh)
print(durgeshnew)    #Output:   [   5   30  210 1680]