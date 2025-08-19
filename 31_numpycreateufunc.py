# To create your own ufunc, you have to define a function , like you do in 
# normal function in python, then you add it to the numpy function with frompyfunc() mwthod.
# Arguments of frompyfunc(): function , inputs, outputs

# Create your own ufunc for addition:
import numpy as np 
def myadd(x, y ):
    return x+y 

myadd = np.frompyfunc(myadd,2,1)
print(myadd([1,2,3,4], [5,6,7,8]))   #Output: [6 8 10 12]

# Checking if this functon in ufunc of not:
import numpy as np 
print(type(np.add))  #Output: <class 'numpy.ufunc'>

# Concatenate()
import numpy as np 
print(type(np.concatenate))      #Output:  <class 'numpy._ArrayFunctionDispatcher'>

# What if ufunc does not exist: (Please comment it while running the codes )
# import numpy as np 
# print(type(np.durgesh))

# Use an if statement to check if the functions is a ufunc or not
import numpy as np 
if type(np.add) == np.ufunc:
    print("Yes, this function is ufunc")
else:
    print("this function is not an ufunc")  #Output: Yes, this function is ufunc