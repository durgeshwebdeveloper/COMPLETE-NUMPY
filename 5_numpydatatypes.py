#Data types in python : string, integer, float, boolean, complex
#Data types in NumPy:
# => i for integer
# => b for boolean
# => u for unsigned integer
# => f for float
# => c for complex
# => m for timedelta
# => M for datetime
# => O for object
# => U for Unicode
# => V for Memory

# Checking the data type of numpy array - dtype
import numpy as np
durgesh = np.array([1,2,3,4,5])
print(durgesh.dtype)   #Ouput:int64

# Checking the data type of numpy array -string
import numpy as np 
durgesh = np.array(["Apple","Banana","Cherry"])
print(durgesh.dtype)   #Ouput:<U6

# Creating array with a defined data type:
import numpy as np
durgesh = np.array([1,2,3,4], dtype="S")
print(durgesh)   #Ouput:[b'1' b'2' b'3' b'4']
print(durgesh.dtype)    #Ouput:|S1

#Now will create an array with data type of 4 byte  int:
import numpy as np
durgesh = np.array([1,2,3,4], dtype="i4")
print(durgesh)   #Ouput:[1 2 3 4]
print(durgesh.dtype)   #Ouput:int32

'''If a type is given in which the elements cannot be casted then numpy will raise error.
What if a value cannot be coverted?
import numpy as np
durgesh = np.array(["a", "2","3" ], dtype="i")
print(durgesh.dtype)'''

#Converting  data type in existing  array - astype()
import numpy as np
durgesh = np.array([1.1,2.1,3.1,4.1])
durgesh1 = durgesh.astype("i")
print(durgesh1)     #Ouput:[1 2 3 4]
print(durgesh1.dtype)    #Ouput:int32

#Converting data type from integer to boolean
import numpy as np
durgesh = np.array([1,0,3])
durgesh1 = durgesh.astype("f")
durgesh2 = durgesh.astype(bool)
print(durgesh1)     #Ouput:[1. 0. 3.]
print(durgesh1.dtype)   #Ouput:float32
print(durgesh2)     #Ouput:[ True False  True]
print(durgesh2.dtype)   #Ouput:bool