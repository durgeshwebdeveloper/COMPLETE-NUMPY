'''Permutation refers to an arrangement of elements like [3,2,1] is permutation of [1,2,3] and vice-versa.
The numpy random module provides 2 methods : shuffle() and permutation().

shuffle() method make changes to the original array.
Now we will randomly shuffle elements for the below array:'''
from numpy import random
import numpy as np 
durgesh = np.array([1,2,3,4,5])
random.shuffle(durgesh)
print(durgesh)    #Output:[2 4 1 5 3]

# Now we will generate a permutation of elements for the below array:
# The permutation() method leaves the original array  unchanged.
from numpy import random 
import numpy as np 
durgesh = np.array([1,2,3,4,5])
print(random.permutation(durgesh))      #Output:[5 4 2 3 1]