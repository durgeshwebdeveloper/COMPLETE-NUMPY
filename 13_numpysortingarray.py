# sort() - The numpy ndarray object has a function which is called sort(), and this will sort a specified array.
import numpy as np 
durgesh = np.array([3,2,0,1])
print(np.sort(durgesh))    # This method is like the copy() 
#Output:[0 1 2 3]

# Sort the array Alphabetically 
import numpy as np 
durgesh = np.array(['banana' , 'cherry', 'apple' ])
print(np.sort(durgesh))    #Output:['apple' 'banana' 'cherry']

# Sort the boolean array:
import numpy as np 
durgesh = np.array([True, False, True])
print(np.sort(durgesh))       #Output:[False  True  True]

# Sort the 2-D array
import numpy as np
durgesh = np.array([[3,2,4],[5, 0, 1]])
print(np.sort(durgesh))        #Output:[[2 3 4]   [0 1 5]]

