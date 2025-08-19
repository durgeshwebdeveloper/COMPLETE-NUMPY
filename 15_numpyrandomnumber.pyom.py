# Random Meaning - something that cannot be predicted logically.
# Now we will generate  a random number from  0 to 100

from numpy import random 
durgesh = random.randint(100)
print(durgesh)    #Output:53

# You can also generate float() via rand() from 0 to 1.
from numpy import random
durgesh = random.rand()
print(durgesh)     #Output:0.736581984990459

# You can also generate random Array.
# We will generate a 1-D array containing 5 random int from 0 to 100:
from numpy import random 
durgesh = random.randint(100, size = (5))
print(durgesh)   #Output:[65 42 50  1 51]

# You can also generate random Array.
# We will generate a 2-D array with 3 rows, each row containing 5 random int from 0 to 100:
from numpy import random
durgesh = random.randint(100, size = (3,5))
print(durgesh)     #Output:[[24  4  5 42 44] [56 65 36 28  8] [96 99 82  5 65]]
 
# You can also generate random Array.
# We will generate a 1-D array containing 5 random float. 
from numpy import random 
durgesh = random.rand(5)
print(durgesh)     #Output:[0.03895249 0.22576064 0.60943618 0.53875292 0.60326364]

# You can also generate random Array.
# We will generate a 2-D array with 3 rows, each containing 5 random float. 
from numpy import random 
durgesh = random.rand(3,5)
print(durgesh)    #Output:[0.35986604 0.70806447 0.90980843 0.90080153 0.88145035][[0.78541006 0.95442153 0.42598647 0.10899056 0.83135895] [0.3889733  0.04730232 0.9906497  0.99200201 0.79185117]]

# You can also generate random numbers from an array.
# choice()

from numpy import random 
durgesh = random.choice([3,5,7,9,1,4,6])
print(durgesh)    #Output:6


# You can also generate random numbers from  a 2-D array.
# choice()
from numpy import random 
durgesh = random.choice([3,5,7,9,1,4,6], size = (3,5))
print(durgesh)    #Output:[[3 4 5 6 7] [9 6 9 3 7] [4 4 1 9 1]]


# Size = Shape of return of an array
# size = (3,5)  => means 3 rows banenge and each row mein 5 elements honge baby