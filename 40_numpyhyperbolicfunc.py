# Hyperbolic Function : numpy provides the ufuncs line sinh(), cosh() and tanh().
# That takes values in radians and produce the corresponding sinh, cosh and tanh values.

# Here we will find the value of sinh of pi/2.
import numpy as np 
durgesh = np.sinh(np.pi/2)
print(durgesh)     #Output: 2.3012989023072947

# Now we will find each cosh values in an array 
import numpy as np 
durgesh = np.array([np.pi/2, np.pi, np.pi/3, np.pi/4])
durgeshnew = np.cosh(durgesh)
print(durgeshnew)      #Output: [ 2.50917848 11.59195328  1.60028686  1.32460909]

# Finding Angles:
# Here we will also find anlges: arcsinh(), arcosh() and arctanh() that takes 
# values in radians and produce the corresponding sinh, soch and tanh values.

# We will now find the angle of 1.0
import numpy as np 
durgesh = np.array([0.1, 0.2, 0.5])
durgeshnew = np.arctanh(durgesh)
print(durgeshnew)     #Output: [0.10033535 0.20273255 0.54930614]