# Getting some elements out of an existing array and creating a new array is called filtering.
# A boolean index list is a list of boolean corresponding to indexes in the array.  {True and False}
 
# Create an array from the element on index 0 to 2:
import numpy as np
durgesh = np.array([41, 42, 43, 44])
durgesh1 = [True, False, True, False]
finaldurgesh = durgesh[durgesh1]
print(finaldurgesh)  #Output: [41 43]

# Now we will ceate a filter array 
# That will return only values higher than 42.
import numpy as np
durgesh = np.array([41, 42, 43, 44])
emptydurgesh = []
for element in durgesh :
    if element > 42:
        emptydurgesh.append(True)
    else:
        emptydurgesh.append(False)
durgeshnew = durgesh[emptydurgesh]
print(emptydurgesh)  #Output:[False, False, True, True]
print(durgeshnew)    #Output:[43 44]

# Create a filter array that will return only even elements from the original array
import numpy as np 
durgesh = np.array([1,2,3,4,5,6,7])
durgeshempty = []
for i in durgesh:
    if i % 2 == 0:
        durgeshempty.append(True)
    else:
        durgeshempty.append(False)
durgeshnew = durgesh[durgeshempty]
print(durgeshempty)  #Output:[False, True, False, True, False, True, False]
print(durgeshnew)    #Output:[2 4 6]

# Yes, you can also create filter directly from array
# That willl return only values higher than 42
import numpy as np
durgesh = np.array([41, 42, 43, 44])
durgeshempty = durgesh > 42
durgeshnew = durgesh[durgeshempty]
print(durgeshempty)   #Output:[False, False, True, True]
print(durgeshnew)     #Output:[43 44]

# Yes, you can also create filter directly from array
# Create a filter array that will return only even elements from the original array
import numpy as np 
durgesh = np.array([1,2,3,4,5,6,7])
durgeshempty =durgesh % 2 == 0
durgeshnew = durgesh[durgeshempty]
print(durgeshempty)    #Output:[False, True, False, True, False, True, False]
print(durgeshnew)      #Output:[2 4 6]
