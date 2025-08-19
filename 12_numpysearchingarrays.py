# Searching array - you can search an array for a certain value and return the indexes that get the match, by using where() function
import numpy as np 
durgesh = np.array([1,2,3,4,5,4,4])
durgeshew = np.array(durgesh == 4)
print(durgeshew)   #Output:[False False False  True False  True  True]

# Now we will find the indexes where the values are even:
import numpy as np 
durgesh = np.array([1,2,3,4,5,6,7,8])
durgesh1 = np.where(durgesh % 2 == 0)
print(durgesh1)    #Output:(array([1, 3, 5, 7]),)

# Now we will find the indexes where the values are odd:
import numpy as np 
durgesh = np.array([1,2,3,4,5,6,7,8])
durgesh1 = np.where(durgesh % 2 == 1)
print(durgesh1)    #Output:(array([0, 2, 4, 6]),)

# Searchsorted() - perform binary search in array.
# We will find the index where the value 7 should inserted.
import numpy as np 
durgesh = np.array([6,7,8,9])
durgesh1 = np.searchsorted(durgesh, 7)
print(durgesh1)    #Output: 1

# Now we will search from right side
import numpy as np 
durgesh = np.array([6,7,8,9])
durgesh1 = np.searchsorted(durgesh, 7, side = 'right')
print(durgesh1)    #Output: 2

# How to search multiple values:
import numpy as np 
durgesh = np.array([1,3,5,7])
durgesh1  = np.searchsorted(durgesh, [ 2, 4, 6])
print(durgesh1)     #Output:[1 2 3]