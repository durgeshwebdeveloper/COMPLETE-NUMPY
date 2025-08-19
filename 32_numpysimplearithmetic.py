# Arithmetic Operators: +, -, /, *
# By using ufunc additional arguments like, where, dtype and out.

# Here now we will use add()
import numpy as np 
durgesh1 = np.array([10,11,12,13,14,15])
durgesh2 = np.array([20,21,22,23,24,25])
durgeshnew = np.add(durgesh1, durgesh2)
print(durgeshnew)    #Output: [30 32 34 36 38 40]

# Example of Subtract() the value
import numpy as np 
durgesh1 = np.array([10,11,12,13,14,15])
durgesh2 = np.array([20,21,22,23,24,25])
durgeshnew = np.subtract(durgesh1, durgesh2)
print(durgeshnew)     #Output: [-10 -10 -10 -10 -10 -10]

# Example of Multiplication()
import numpy as np 
durgesh1 = np.array([10,11,12,13,14,15])
durgesh2 = np.array([20,21,22,23,24,25])
durgeshnew = np.multiply(durgesh1, durgesh2)
print(durgeshnew)     #Output: [200 231 264 299 336 375]


# Example of divide()
import numpy as np 
durgesh1 = np.array([10,11,12,13,14,15])
durgesh2 = np.array([20,21,22,23,24,25])
durgeshnew = np.divide(durgesh1, durgesh2)
print(durgeshnew)     #Output: [0.5        0.52380952 0.54545455 0.56521739 0.58333333 0.6       ]

# power() function raises the value from the 1st array to the power of the values of the 2nd array and retufn the results in a new array.
import numpy as np 
durgesh1 = np.array([1,2,3,4,5,6])
durgesh2 = np.array([3,5,6,8,2,33])
durgeshnew = np.power(durgesh1, durgesh2)
print(durgeshnew)   #Output:[1   32   729   65536  25   5527454985320660992]

# Remainder => mod() and remainder() functions return the ramainder of the 1st array corresponding to the 2nd array, and result in the new array.
import numpy as np 
durgesh1 = np.array([10,20,30,40,50,60])
durgesh2 = np.array([3,7,9,8,2,33])
durgeshnew = np.mod(durgesh1, durgesh2)
print(durgeshnew)    #Output: [ 1  6  3  0  0 27]

# By using the remainder() 
import numpy as np 
durgesh1 = np.array([10,20,30,40,50,60])
durgesh2 = np.array([3,7,9,8,2,33])
durgeshnew = np.remainder(durgesh1, durgesh2)
print(durgeshnew)    #Output: [ 1  6  3  0  0 27]

# Quotient and Mod(Remainder)
# The divmod() function return both the quotient and mod.
import numpy as np 
durgesh1 = np.array([10,20,30,40,50,60])
durgesh2 = np.array([3,7,9,8,2,33])
durgeshnew = np.divmod(durgesh1, durgesh2)
print(durgeshnew)    #Output: (array([ 3,  2,  3,  5, 25,  1]), array([ 1,  6,  3,  0,  0, 27]))

# absolute() and abs() - do the same operation but here we should use absolute() to avoid confusion with python in-built function math.abs().
import numpy as np 
durgesh = np.array([-1,-2,-3,-4,-5])
durgeshnew = np.absolute(durgesh)
print(durgeshnew)    #Output: [1 2 3 4 5]