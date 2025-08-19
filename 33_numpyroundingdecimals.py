# Rounding Decimals : there are 5 ways of rounding off the decimals in numpy : truncation, fix, rounding, floor, ceil.

# Truncation: trunc() and fix()
# Here  we are truncating the below array these command remove the decimals and return the float number closest to zero.

import numpy as np 
durgesh = np.trunc([-3.166, 3.166])
print(durgesh)   #Output: [-3.  3.]

# fix() example
import numpy as np 
durgesh = np.fix([-3.1666, 3.166 ])   
print(durgesh)     #Output:  [-3.  3.]

# rounding(): the around() function increments preceding digit or decimal by nearest to 1 if n > 5 or n < 5  = 0.
import numpy as np 
durgesh = np.around(3.166, 2)
print(durgesh)     #Output: 3.17

# float() - round off decimals to the lowest integer.
import numpy as np 
durgesh = np.floor([-3.166, 3.667])
print(durgesh)      #Output: [-4.  3.]

# ceil() - round off decimals to upper integer.
import numpy as np 
durgesh = np.ceil([-3.1666, 3.667])
print(durgesh)     #Output: [-3.  4.]